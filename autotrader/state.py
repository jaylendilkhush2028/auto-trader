"""JSON state persisted in state/ (committed by the GitHub Action so the dashboard can read it)."""
from __future__ import annotations

import json
import os
import math
from datetime import date, datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from .config import RESULTS_DIR, STATE_DIR


def _default(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return None if not math.isfinite(o) else float(o)
    if isinstance(o, (pd.Timestamp, datetime, date)):
        return o.isoformat()[:10] if isinstance(o, (date, pd.Timestamp)) and not isinstance(o, datetime) or (isinstance(o, pd.Timestamp) and o == o.normalize()) else o.isoformat()
    if isinstance(o, np.ndarray):
        return o.tolist()
    raise TypeError(type(o))


def _clean(o):
    if isinstance(o, float) and not math.isfinite(o):
        return None
    if isinstance(o, dict):
        return {str(k): _clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_clean(v) for v in o]
    return o


def read(name: str, default=None):
    p = STATE_DIR / name
    if not p.exists():
        return {} if default is None else default
    return json.loads(p.read_text())


def write(name: str, obj) -> Path:
    p = STATE_DIR / name
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(f".{p.name}.{os.getpid()}.tmp")   # atomic: a worker stopped mid-write leaves no half file
    tmp.write_text(json.dumps(_clean(obj), default=_default, indent=1))
    os.replace(tmp, p)
    return p


def write_result(strategy: str, obj) -> Path:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    return write(f"results/{strategy}.json", obj)


def read_result(strategy: str) -> dict:
    return read(f"results/{strategy}.json")


def now() -> str:
    return datetime.now(timezone.utc).replace(tzinfo=None).replace(microsecond=0).isoformat() + "Z"
