from importlib import import_module
from pathlib import Path

# Automatically import all Python model modules
models_directory = Path(__file__).parent

for file in models_directory.glob("*.py"):
    if file.name == "__init__.py":
        continue

    module_name = file.stem
    import_module(f"{__name__}.{module_name}")

