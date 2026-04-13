from __future__ import annotations

import json
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DIST_ROOT = ROOT / ".edgeone-dist"
FUNCTIONS_ROOT = DIST_ROOT / "cloud-functions"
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


def write_package_json() -> None:
    package_json = {
        "name": "qexo-edgeone",
        "private": True,
        "version": "0.0.0",
    }
    (DIST_ROOT / "package.json").write_text(
        json.dumps(package_json, indent=2, ensure_ascii=True) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    if DIST_ROOT.exists():
        shutil.rmtree(DIST_ROOT)

    APP_ROOT.mkdir(parents=True, exist_ok=True)

    for name in SOURCE_DIRS:
        copy_tree(name)

    for name in SOURCE_FILES:
        copy_file(name)

    shutil.copy2(ROOT / "requirements.txt", FUNCTIONS_ROOT / "requirements.txt")
    shutil.copy2(ROOT / "cloud-functions" / "index.py", FUNCTIONS_ROOT / "index.py")

    write_package_json()

    print(f"Prepared EdgeOne bundle at {DIST_ROOT}")


if __name__ == "__main__":
    main()
