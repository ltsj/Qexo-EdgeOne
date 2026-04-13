from __future__ import annotations

import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
LEGACY_DIST_ROOT = ROOT / ".edgeone-dist"
STATIC_OUTPUT_ROOT = ROOT / ".edgeone-static"
FUNCTIONS_ROOT = ROOT / "cloud-functions"
APP_ROOT = FUNCTIONS_ROOT / "app"

SOURCE_DIRS = ("core", "hexoweb", "templates", "db")
SOURCE_FILES = ("manage.py",)
IGNORE_PATTERNS = shutil.ignore_patterns(
    "__pycache__",
    "*.pyc",
    ".DS_Store",
    ".git",
    ".idea",
    ".pytest_cache",
    ".mypy_cache",
)


def copy_tree(name: str) -> None:
    src = ROOT / name
    dst = APP_ROOT / name
    shutil.copytree(src, dst, ignore=IGNORE_PATTERNS)


def copy_file(name: str) -> None:
    src = ROOT / name
    dst = APP_ROOT / name
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)

def reset_dir(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)


def main() -> None:
    if LEGACY_DIST_ROOT.exists():
        shutil.rmtree(LEGACY_DIST_ROOT)

    reset_dir(APP_ROOT)
    reset_dir(STATIC_OUTPUT_ROOT)

    for name in SOURCE_DIRS:
        copy_tree(name)

    for name in SOURCE_FILES:
        copy_file(name)

    # Prevent EdgeOne from misclassifying copied helper files as extra WSGI/ASGI entrypoints.
    for helper_name in ("wsgi.py", "asgi.py"):
        helper_path = APP_ROOT / "core" / helper_name
        if helper_path.exists():
            helper_path.unlink()

    shutil.copy2(ROOT / "requirements.txt", FUNCTIONS_ROOT / "requirements.txt")
    (STATIC_OUTPUT_ROOT / ".gitkeep").write_text("", encoding="utf-8")

    print(f"Prepared EdgeOne helper files at {APP_ROOT}")


if __name__ == "__main__":
    main()
