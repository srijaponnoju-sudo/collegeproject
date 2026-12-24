"""Project-relative path handling."""
import os
from pathlib import Path

from acd.utils.errors import ConfigError


def project_root() -> Path:
    """Return ACD_ROOT if set, otherwise the folder holding pyproject.toml."""
    if os.environ.get("ACD_ROOT"):
        return Path(os.environ["ACD_ROOT"]).resolve()
    for parent in Path(__file__).resolve().parents:
        if (parent / "pyproject.toml").exists():
            return parent
    raise ConfigError("Project root not found. Set the ACD_ROOT environment variable.")


def resolve_inside(relative: str, root: Path | None = None) -> Path:
    """Resolve a relative path and refuse anything that leaves the project."""
    base = (root or project_root()).resolve()
    target = (base / relative).resolve()
    if not target.is_relative_to(base):
        raise ConfigError(f"Path leaves the project folder: {relative}")
    return target
