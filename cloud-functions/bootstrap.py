import os
import sys
from pathlib import Path
from threading import Lock


FUNCTIONS_ROOT = Path(__file__).resolve().parent
APP_ROOT = FUNCTIONS_ROOT / "app"
_app_lock = Lock()
_wsgi_app = None


def setup_python_path() -> None:
    if not APP_ROOT.exists():
        raise RuntimeError("Missing EdgeOne app bundle. Run `python3 scripts/prepare_edgeone.py` first.")

    app_root = str(APP_ROOT)
    if app_root not in sys.path:
        sys.path.insert(0, app_root)

    os.environ.setdefault("QEXO_RUNTIME", "edgeone")
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")


def get_application():
    global _wsgi_app

    if _wsgi_app is not None:
        return _wsgi_app

    with _app_lock:
        if _wsgi_app is None:
            setup_python_path()
            from django.core.wsgi import get_wsgi_application

            _wsgi_app = get_wsgi_application()

    return _wsgi_app
