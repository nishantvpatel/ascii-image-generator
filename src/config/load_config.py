"""Load & merge configuration sources (defaults + CLI args dict + environment in future)."""
from __future__ import annotations
from typing import Dict, Any
from .defaults import DEFAULT_CONFIG


def load_config(cli_args: Dict[str, Any] | None = None) -> Dict[str, Any]:
    cfg = DEFAULT_CONFIG.copy()
    if cli_args:
        for k, v in cli_args.items():
            if v is not None:
                cfg[k] = v
    return cfg
