import uuid
from datetime import datetime
from typing import Annotated, Any, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

Band = Annotated[float, Field(ge=0, le=9, multiple_of=0.5)]


class ProgressSnapshotBase(BaseModel):
    listening_band: Band | None = None
    reading_band: Band | None = None
    writing_band: Band | None = None
    speaking_band: Band | None = None
    overall_band: Band | None = None

    model_config = ConfigDict(from_attributes=True)


# Internal only: written by the scoring service or a scheduled job
class ProgressSnapshotCreate(ProgressSnapshotBase):
    user_id: uuid.UUID
    snapshot_data: dict[str, Any] | None = None

    @model_validator(mode="after")
    def compute_overall(self) -> Self:
        bands = [self.listening_band, self.reading_band,
                 self.writing_band, self.speaking_band]
        if self.overall_band is None and all(b is not None for b in bands):
            avg = sum(bands) / 4
            # IELTS rounding: .25 rounds up to .5, .75 rounds up to the next band
            self.overall_band = int(avg * 2 + 0.5) / 2
        return self


# Lightweight point for progress charts: no snapshot_data
class ProgressSnapshotPoint(ProgressSnapshotBase):
    id: uuid.UUID
    created_at: datetime


# Detail view: includes the raw data blob
class ProgressSnapshotResponse(ProgressSnapshotPoint):
    snapshot_data: dict[str, Any] | None = None
