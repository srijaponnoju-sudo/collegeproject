"""Load and validate the YAML files in configs/."""
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator

from acd.utils.errors import ConfigError
from acd.utils.paths import project_root, resolve_inside


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Paths(Strict):
    raw: str
    interim: str
    processed: str
    feature_mappings: str
    models: str
    model_metadata: str
    experiments: str
    logs: str


class Features(Strict):
    label_column: str | None
    features: list[str]
    excluded_columns: list[str]


class Training(Strict):
    seed: int = Field(ge=0, lt=2**32)
    validation_fraction: float = Field(gt=0, lt=1)
    test_fraction: float = Field(gt=0, lt=1)
    device: Literal["auto", "cpu", "cuda"]

    @model_validator(mode="after")
    def leaves_training_data(self):
        if self.validation_fraction + self.test_fraction >= 1:
            raise ValueError("validation + test fractions must be below 1")
        return self


class Evaluation(Strict):
    metrics: list[str] = Field(min_length=1)
    calibration_bins: int = Field(ge=2)


class Logging(Strict):
    level: Literal["DEBUG", "INFO", "WARNING", "ERROR"]
    file: str
    max_bytes: int = Field(gt=0)
    backup_count: int = Field(ge=0)


class Dashboard(Strict):
    title: str
    port: int = Field(ge=1024, le=65535)
    address: str


class Monitoring(Strict):
    enabled: bool
    interface: str | None
    psi_threshold: float = Field(gt=0)
    ks_alpha: float = Field(gt=0, lt=1)


class Config(Strict):
    paths: Paths
    features: Features
    training: Training
    models: dict[str, dict]
    evaluation: Evaluation
    logging: Logging
    dashboard: Dashboard
    monitoring: Monitoring


def load_config(config_dir: Path | None = None) -> Config:
    directory = config_dir or project_root() / "configs"
    sections = {}
    for name in Config.model_fields:
        path = directory / f"{name}.yaml"
        try:
            sections[name] = yaml.safe_load(path.read_text(encoding="utf-8"))
        except (OSError, yaml.YAMLError) as exc:
            raise ConfigError(f"Cannot read {path}: {exc}") from exc
    try:
        config = Config(**sections)
    except ValidationError as exc:
        raise ConfigError(f"Invalid configuration: {exc}") from exc
    for value in config.paths.model_dump().values():
        resolve_inside(value)
    return config
