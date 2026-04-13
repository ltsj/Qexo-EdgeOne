import os
import sys
from pathlib import Path

FUNCTIONS_ROOT = Path(__file__).resolve().parent
APP_ROOT = FUNCTIONS_ROOT / "app"

if not APP_ROOT.exists():
    raise RuntimeError("Missing EdgeOne app bundle. Run `python3 scripts/prepare_edgeone.py` first.")

sys.path.insert(0, str(APP_ROOT))

os.environ.setdefault("QEXO_RUNTIME", "edgeone")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")

from django.core.wsgi import get_wsgi_application

application = app = get_wsgi_application()
