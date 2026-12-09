"""Backlog idea #12837 (liquidity_sweep). Generated from research/backlog.jsonl.

[9 Liquidity sweep / 25 Liquidity grab] Trade below the n-bar low then close back above it; exit on a close above the prior bar's high. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12837
    family = "liquidity_sweep"
    description = "[9 Liquidity sweep / 25 Liquidity grab] Trade below the n-bar low then close back above it; exit on a close above the prior bar's high. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published."
    source = "Osler, 'Currency Orders and Exchange Rate Dynamics: An Explanation for the Predictive Success of Technical Analysis' (J. Finance 2003): stop-loss cascades through round levels https://doi.org/10.1111/1540-6261.00594"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {}
    overlays = []
