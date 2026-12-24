"""Metadata stored next to every trained model."""
import platform
from datetime import datetime, timezone
from importlib import metadata

from pydantic import BaseModel, ConfigDict, Field


def software_versions() -> dict[str, str]:
    versions = {"python": platform.python_version()}
    for name in ("numpy", "pandas", "scikit-learn", "xgboost", "shap", "torch"):
        try:
            versions[name] = metadata.version(name)
        except metadata.PackageNotFoundError:
            versions[name] = "not installed"
    return versions


class ModelMetadata(BaseModel):
    model_config = ConfigDict(extra="forbid", protected_namespaces=())

    model_name: str
    model_version: str
    dataset_name: str
    dataset_version: str
    split_info: dict
    feature_schema: list[str] = Field(min_length=1)
    parameters: dict
    seed: int
    metrics: dict[str, float]
    artifact_path: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    software: dict[str, str] = Field(default_factory=software_versions)
