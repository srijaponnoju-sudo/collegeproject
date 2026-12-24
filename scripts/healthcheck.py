"""Check Python, packages, configuration and device. Exit code 1 means a failure."""
import importlib
import sys

from acd.utils.config import load_config
from acd.utils.errors import ACDError
from acd.utils.logger import setup_logging
from acd.utils.paths import resolve_inside
from acd.utils.seeds import select_device

PACKAGES = ["numpy", "pandas", "pyarrow", "scipy", "sklearn", "xgboost", "shap",
            "streamlit", "plotly", "pydantic", "yaml", "joblib", "pytest", "torch"]


def main() -> int:
    failed = sys.version_info[:2] != (3, 14)
    print(f"Python {sys.version.split()[0]}: {'FAIL (need 3.14)' if failed else 'OK'}")
    for name in PACKAGES:
        try:
            module = importlib.import_module(name)
            print(f"  OK   {name} {getattr(module, '__version__', '')}")
        except Exception as exc:  # native libraries can fail in several ways
            print(f"  FAIL {name}: {exc}")
            failed = True
    try:
        config = load_config()
        setup_logging(resolve_inside(config.paths.logs), **config.logging.model_dump())
        print(f"Configuration OK. Device: {select_device(config.training.device)}")
    except ACDError as exc:
        print(f"Configuration FAIL: {exc}")
        failed = True
    print("HEALTH CHECK FAILED" if failed else "HEALTH CHECK PASSED")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
