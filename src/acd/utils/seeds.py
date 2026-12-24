"""Reproducible seeds and device selection."""
import logging
import os
import random

import numpy as np

from acd.utils.errors import ConfigError

log = logging.getLogger("acd.seeds")


def _torch():
    """Return torch, or None if it cannot be imported."""
    try:
        import torch
        return torch
    except (ImportError, OSError) as exc:
        log.warning("PyTorch unavailable: %s", exc)
        return None


def set_seed(seed: int) -> None:
    # PYTHONHASHSEED only affects processes started after this point.
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed)
    np.random.seed(seed)
    torch = _torch()
    if torch:
        torch.manual_seed(seed)


def select_device(requested: str = "auto") -> str:
    if requested == "cpu":
        return "cpu"
    torch = _torch()
    if torch and torch.cuda.is_available():
        return "cuda"
    if requested == "cuda":
        raise ConfigError("CUDA requested but unavailable. Set device to auto or cpu.")
    return "cpu"
