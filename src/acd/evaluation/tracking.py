"""One folder per experiment run."""
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

from acd.models.metadata import software_versions
from acd.utils.errors import ConfigError

CATEGORIES = ("baseline", "proposed", "cross_network", "ablation")


def start_run(experiments_dir: Path, category: str, config: dict, seed: int) -> Path:
    if category not in CATEGORIES:
        raise ConfigError(f"Unknown experiment category: {category}")
    now = datetime.now(timezone.utc)
    run = experiments_dir / category / f"{now:%Y%m%dT%H%M%SZ}-{uuid.uuid4().hex[:6]}"
    run.mkdir(parents=True)
    record = {"created_at": now.isoformat(), "seed": seed, "config": config,
              "software": software_versions()}
    (run / "run.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    return run
