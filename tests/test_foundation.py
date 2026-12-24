import shutil
import sys

import numpy as np
import pandas as pd
import pytest

from acd.data.validation import quality_report, require_columns
from acd.evaluation.tracking import start_run
from acd.models.metadata import ModelMetadata
from acd.utils.config import load_config
from acd.utils.errors import ConfigError, DataValidationError
from acd.utils.logger import setup_logging
from acd.utils.paths import project_root, resolve_inside
from acd.utils.seeds import select_device, set_seed


def test_config_loads():
    assert load_config().training.seed == 42


@pytest.mark.parametrize("name, text", [
    ("training", "seed: -1\nvalidation_fraction: 0.6\ntest_fraction: 0.6\ndevice: auto\n"),
    ("monitoring", "enabled: false\n"),
    ("paths", "[broken"),
])
def test_bad_config_rejected(tmp_path, name, text):
    shutil.copytree(project_root() / "configs", tmp_path / "configs")
    (tmp_path / "configs" / f"{name}.yaml").write_text(text)
    with pytest.raises(ConfigError):
        load_config(tmp_path / "configs")


def test_paths(tmp_path):
    assert resolve_inside("data/raw", tmp_path) == tmp_path.resolve() / "data" / "raw"
    with pytest.raises(ConfigError):
        resolve_inside("../outside", tmp_path)


def test_logging(tmp_path):
    log = setup_logging(tmp_path)
    log.info("hello")
    assert "hello" in (tmp_path / "acd.log").read_text(encoding="utf-8")
    for handler in list(log.handlers):
        handler.close()
        log.removeHandler(handler)


def test_validation():
    frame = pd.DataFrame({"a": [1.0, 1.0, np.inf, None], "b": [2, 2, 3, 4]})
    report = quality_report(frame)
    assert (report["missing_values"], report["infinite_values"], report["duplicate_rows"]) == (1, 1, 1)
    with pytest.raises(DataValidationError):
        require_columns(frame, ["label"])
    with pytest.raises(DataValidationError):
        require_columns(frame.iloc[0:0], ["a"])


def test_seed_and_device():
    set_seed(7)
    first = np.random.rand(3)
    set_seed(7)
    assert np.array_equal(first, np.random.rand(3))
    assert select_device("cpu") == "cpu"


def test_metadata_requires_features():
    with pytest.raises(ValueError):
        ModelMetadata(model_name="m", model_version="1", dataset_name="d", dataset_version="1",
                      split_info={}, feature_schema=[], parameters={}, seed=1,
                      metrics={}, artifact_path="x")


def test_tracking(tmp_path):
    assert (start_run(tmp_path, "baseline", {}, 1) / "run.json").exists()
    with pytest.raises(ConfigError):
        start_run(tmp_path, "other", {}, 1)


def test_environment():
    assert sys.version_info[:2] == (3, 14)
    import shap, sklearn, xgboost  # noqa: F401
