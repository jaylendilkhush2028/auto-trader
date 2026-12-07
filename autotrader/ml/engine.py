"""Datasets, leak-safe training windows, walk-forward prediction and the trading rule.

Leakage rules used everywhere in this module
--------------------------------------------
* A training row i has a label (did the price rise over the next h days?) that is
  only known at the close of day i+h. A model used at the close of day p may only
  train on rows with i + h <= p.
* In cross-validation the training rows whose label window overlaps a test block are
  removed ("purge"), and so are the rows right after a test block ("embargo"),
  because their features were computed from prices inside the test block.
"""
from __future__ import annotations

import os
import warnings
from dataclasses import dataclass

import numpy as np
import pandas as pd

from ..strategy import MarketData
from . import features
from .model import Ensemble

FAST = os.environ.get("AUTOTRADER_ML_FAST") == "1"   # tests only: same logic, tiny training

DEFAULTS = {
    "mode": "timing", "top_k": 1, "horizon": 5, "label": "abs",
    "groups": ["momentum", "trend", "volatility", "market"],
    "hidden": [16], "l2": 1e-3, "epochs": 30, "n_models": 1, "threshold": 0.5,
    "smooth": 1, "vol_target": None, "refit_months": 3, "min_train_days": 756,
    "max_train_days": 2520, "seed": 0,
}


def full_params(params: dict) -> dict:
    p = {**DEFAULTS, **params}
    if FAST:
        p["epochs"], p["n_models"] = min(p["epochs"], 2), 1
    return p


@dataclass
class Dataset:
    dates: pd.DatetimeIndex
    trade: list
    X: np.ndarray          # (T, S, F)
    y: np.ndarray          # (T, S) 1/0 label, NaN when the outcome is not known in this data
    rets: np.ndarray       # (T, S) close-to-close return of day t (known at close t)
    vol: np.ndarray        # (T, S) 21-day realized vol, annualized
    valid: np.ndarray      # (T, S) features usable

    @property
    def first_valid(self) -> int:
        any_ok = self.valid.any(axis=1)
        return int(any_ok.argmax()) if any_ok.any() else len(self.dates)


def build(data: MarketData, p: dict) -> Dataset:
    trade = [s for s in p["trade"] if s in data.close.columns]
    X, _ = features.compute(data, trade, p["groups"])
    c = data.close[trade].to_numpy(dtype=float)
    h = p["horizon"]
    # LABEL (training target only): outcome h days after row i. Rows whose outcome lies
    # beyond the data are NaN, and the walk-forward/CV code only trains on rows whose
    # outcome was already known at training time (i + h <= p). Never used as a feature.
    fwd = np.full_like(c, np.nan)
    if len(c) > h:
        fwd[:-h] = c[h:] / c[:-h] - 1
    if p["label"] == "rel" and len(trade) > 1:
        with np.errstate(all="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            med = np.nanmedian(fwd, axis=1, keepdims=True)
        y = np.where(np.isnan(fwd), np.nan, (fwd > med).astype(float))
    else:
        y = np.where(np.isnan(fwd), np.nan, (fwd > 0).astype(float))
    rets = np.vstack([np.zeros((1, len(trade))), c[1:] / c[:-1] - 1]) if len(c) else c
    rets = np.nan_to_num(rets)
    valid = np.isfinite(X).all(axis=2) & np.isfinite(c)
    return Dataset(data.close.index, trade, X, y, rets, features.realized_vol(data, trade), valid)


def _rows(ds: Dataset, mask_t: np.ndarray):
    """Flatten (t, s) rows allowed by a time mask that have features and a known label."""
    m = mask_t[:, None] & ds.valid & np.isfinite(ds.y)
    return ds.X[m], ds.y[m]


def fit(ds: Dataset, train_t: np.ndarray, p: dict, seed: int) -> Ensemble | None:
    X, y = _rows(ds, train_t)
    if len(X) < 200 or y.min() == y.max():
        return None
    return Ensemble(p, seed).fit(X, y)


def predict(model: Ensemble | None, ds: Dataset, rows_t: np.ndarray) -> np.ndarray:
    out = np.full(ds.valid.shape, np.nan)
    if model is None:
        return out
    m = rows_t[:, None] & ds.valid
    if m.any():
        out[m] = model.predict_proba(ds.X[m])
    return out


def refit_positions(ds: Dataset, p: dict) -> list[int]:
    """Calendar-anchored refit days (first session of every `refit_months` block) once
    `min_train_days` sessions of history exist. Same answer on truncated data."""
    d = ds.dates
    if len(d) == 0:
        return []
    block = (d.year * 12 + d.month - 1) // p["refit_months"]
    starts = np.flatnonzero(np.r_[True, block[1:] != block[:-1]])
    first = ds.first_valid + p["min_train_days"]
    out = [int(s) for s in starts if s >= first]
    if first < len(d) and (not out or out[0] != first):
        out = [first] + out
    return sorted(set(out))


def walk_forward(ds: Dataset, p: dict, start: int = 0) -> np.ndarray:
    """Out-of-sample probabilities. Model refit at day r predicts days r .. next refit - 1
    using only rows whose outcome was known by the close of day r."""
    T = len(ds.dates)
    proba = np.full(ds.valid.shape, np.nan)
    refits = refit_positions(ds, p)
    pos = np.arange(T)
    for k, r in enumerate(refits):
        end = refits[k + 1] if k + 1 < len(refits) else T
        if end <= start:
            continue
        train = (pos + p["horizon"] <= r) & (pos >= r - p["max_train_days"])
        seed = p["seed"] + int(ds.dates[r].strftime("%Y%m%d"))
        model = fit(ds, train, p, seed)
        rows = (pos >= max(r, start)) & (pos < end)
        part = predict(model, ds, rows)
        proba[rows] = part[rows]
    return proba


def to_weights(proba: np.ndarray, ds: Dataset, p: dict) -> np.ndarray:
    """Trading rule: probabilities -> target weights (causal; |weights| sum <= 1)."""
    pr = proba
    if p["smooth"] > 1:
        pr = pd.DataFrame(proba).ewm(span=p["smooth"], adjust=False, ignore_na=True).mean().to_numpy().copy()
        pr[np.isnan(proba)] = np.nan
    S = pr.shape[1]
    on = np.nan_to_num(pr, nan=0.0) > p["threshold"]
    if p["mode"] == "rotation" and S > 1:
        k = max(1, min(p["top_k"], S))
        score = np.where(on, np.nan_to_num(pr, nan=-1.0), -np.inf)
        rank = (-score).argsort(axis=1).argsort(axis=1)
        w = ((rank < k) & on).astype(float) / k
    else:
        w = on.astype(float) / S
    if p["vol_target"]:
        scale = np.clip(p["vol_target"] / np.where(ds.vol > 0, ds.vol, np.nan), 0, 1)
        w = w * np.nan_to_num(scale, nan=0.0)
    return w


def daily_returns(w: np.ndarray, ds: Dataset, cost_bps: float, active_t: np.ndarray | None = None):
    """Net return earned on day t+1 by holding weights decided at close t (engine convention)."""
    T = len(ds.dates)
    if active_t is None:
        active_t = np.ones(T, bool)
    w = np.where(active_t[:, None], w, 0.0)
    held = np.vstack([np.zeros((1, w.shape[1])), w[:-1]])      # weight held during day t
    gross = (held * ds.rets).sum(axis=1)
    turn = np.abs(np.diff(np.vstack([np.zeros((1, w.shape[1])), held]), axis=0)).sum(axis=1)
    net = gross - turn * cost_bps / 1e4
    inside = np.r_[False, active_t[:-1]]                         # day t counts if decided inside
    return net[inside], held[inside]
