from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
STRATEGY_DIR = ROOT / "strategies"
STATE_DIR = ROOT / "state"
RESULTS_DIR = STATE_DIR / "results"
REPORTS_DIR = ROOT / "reports"
STAGES = ("candidates", "forward_test", "approved", "rejected")


@lru_cache(maxsize=1)
def settings() -> dict:
    path = Path(os.environ.get("AUTOTRADER_CONFIG", ROOT / "config" / "settings.yaml"))
    with open(path) as fh:
        return yaml.safe_load(fh)


def alpaca_keys() -> tuple[str | None, str | None]:
    """Keys only ever come from the environment (or a local, git-ignored .env)."""
    _load_dotenv()
    return os.environ.get("ALPACA_API_KEY"), os.environ.get("ALPACA_SECRET_KEY")


def has_alpaca_keys() -> bool:
    k, s = alpaca_keys()
    return bool(k and s)


def _load_dotenv() -> None:
    env = ROOT / ".env"
    if not env.exists():
        return
    for line in env.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        os.environ.setdefault(key.strip(), val.strip().strip('"').strip("'"))
