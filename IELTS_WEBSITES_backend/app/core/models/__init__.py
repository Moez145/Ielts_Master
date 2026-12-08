from importlib import import_module
from pathlib import Path

# Get the models directory
models_dir = Path(__file__).parent

# Import every Python model module
for file in sorted(models_dir.glob("*.py")):
    if file.stem != "__init__":
        import_module(f"{__name__}.{file.stem}")
