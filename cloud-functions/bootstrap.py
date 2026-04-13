import os
import sys
from pathlib import Path
import threading
import traceback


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


def patch_django_registry_for_edgeone() -> None:
    from django.apps.registry import Apps

    if getattr(Apps, "_qexo_edgeone_patched", False):
        return

    original_populate = Apps.populate

    def populate(self, installed_apps=None):
        owner = getattr(self, "_qexo_populate_owner", None)
        current = threading.get_ident()

        if self.ready:
            return

        if self.loading:
            if owner == current:
                print("Qexo EdgeOne: suppressed reentrant Apps.populate() call")
                print("".join(traceback.format_stack(limit=24)))
                return

            self.ready_event.wait(timeout=10)
            if self.ready:
                return

        self._qexo_populate_owner = current
        try:
            return original_populate(self, installed_apps)
        except Exception:
            print("Qexo EdgeOne: Apps.populate() failed with the original exception:")
            print(traceback.format_exc())
            self.loading = False
            raise
        finally:
            if getattr(self, "_qexo_populate_owner", None) == current:
                self._qexo_populate_owner = None

    Apps.populate = populate
    Apps._qexo_edgeone_patched = True
