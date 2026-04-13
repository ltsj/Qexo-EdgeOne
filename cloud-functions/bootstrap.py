import os
import sys
from pathlib import Path


FUNCTIONS_ROOT = Path(__file__).resolve().parent
APP_ROOT = FUNCTIONS_ROOT / "app"


def setup_python_path() -> None:
    if not APP_ROOT.exists():
        raise RuntimeError("Missing EdgeOne app bundle. Run `python3 scripts/prepare_edgeone.py` first.")

    app_root = str(APP_ROOT)
    if app_root not in sys.path:
        sys.path.insert(0, app_root)

    os.environ.setdefault("QEXO_RUNTIME", "edgeone")
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
