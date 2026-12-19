import uuid

from fastapi import HTTPException
from sqlalchemy import delete, func, select, update
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import selectinload


@router.put("/admin/users/{user_id}/roles", response_model=list[UserRoleResponse])
async def set_user_roles(
    user_id: uuid.UUID,
    data: UserRoleSet,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(require_admin),
):
    if user_id == admin.id:
        raise HTTPException(403, "You cannot change your own roles")

    target = await db.get(User, user_id)
    if target is None:
        raise HTTPException(404, "User not found")
    if target.is_superuser and not admin.is_superuser:
        raise HTTPException(403, "Only a superuser can change a superuser's roles")

    wanted = set(data.role_ids)
    roles = (await db.scalars(select(Role).where(Role.id.in_(wanted)))).all() if wanted else []
    if {r.id for r in roles} != wanted:
        raise HTTPException(422, "One or more roles do not exist")

    admin_role = await db.scalar(select(Role).where(Role.name == "admin"))
    if admin_role is not None:
        if admin_role.id in wanted and not admin.is_superuser:
            # Also blocks granting admin when the target doesn't already have it
            already = await db.scalar(
                select(func.count()).where(
                    UserRole.user_id == user_id, UserRole.role_id == admin_role.id
                )
            )
            if not already:
                raise HTTPException(403, "Only a superuser can assign the admin role")

        # Lock admin holders so concurrent removals can't both succeed
        holders = (
            await db.scalars(
                select(UserRole.user_id)
                .where(UserRole.role_id == admin_role.id)
                .with_for_update()
            )
        ).all()
        if admin_role.id not in wanted and user_id in holders and len(holders) <= 1:
            raise HTTPException(409, "Cannot remove the last admin")

    current = set(
        (await db.scalars(select(UserRole.role_id).where(UserRole.user_id == user_id))).all()
    )
    to_remove, to_add = current - wanted, wanted - current

    if to_remove:
        await db.execute(
            delete(UserRole).where(
                UserRole.user_id == user_id, UserRole.role_id.in_(to_remove)
            )
        )
    if to_add:
        await db.execute(
            insert(UserRole).values(
                [{"user_id": user_id, "role_id": rid, "assigned_by": admin.id} for rid in sorted(to_add, key=str)]
            )
        )

    if to_remove or to_add:
        db.add(AuditLog(
            user_id=admin.id,
            action="user.roles.set",
            entity_type="user",
            entity_id=user_id,
            metadata_={
                "added": sorted(str(r) for r in to_add),
                "removed": sorted(str(r) for r in to_remove),
            },
        ))
        # Demotions must take effect now, not when the refresh token expires
        await db.execute(
            update(RefreshToken)
            .where(RefreshToken.user_id == user_id, RefreshToken.revoked_at.is_(None))
            .values(revoked_at=func.now())
        )
    await db.commit()

    rows = await db.scalars(
        select(UserRole)
        .where(UserRole.user_id == user_id)
        .options(selectinload(UserRole.role))
        .order_by(UserRole.assigned_at)
    )
    return rows.all()