import importlib.util
import sys
from pathlib import Path

_REPORTS_DIR = Path(__file__).parent.parent.parent / "custom_reports"


def load_custom_reports() -> None:
    if not _REPORTS_DIR.is_dir():
        return
    for path in sorted(_REPORTS_DIR.glob("*.py")):
        if path.name.startswith("_"):
            continue
        module_name = f"_reports_.{path.stem}"
        try:
            spec = importlib.util.spec_from_file_location(module_name, path)
            module = importlib.util.module_from_spec(spec)
            sys.modules[module_name] = module
            spec.loader.exec_module(module)
        except Exception as exc:  # noqa: BLE001
            print(f"warning: plugin {path.name}: {exc}", file=sys.stderr)
