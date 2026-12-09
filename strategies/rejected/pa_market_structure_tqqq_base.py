"""Backlog idea #12766 (market_structure). Generated from research/backlog.jsonl.

[6 Market structure] Swing-point structure: buy breaks of the last swing high (BOS in an uptrend or CHoCH after a downtrend), exit on a break of the last swing low. On TQQQ (daily), settings as published.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12766
    family = "market_structure"
    description = "[6 Market structure] Swing-point structure: buy breaks of the last swing high (BOS in an uptrend or CHoCH after a downtrend), exit on a break of the last swing low. On TQQQ (daily), settings as published."
    source = "Lo, Mamaysky & Wang (J. Finance 2000) kernel swing detection; Dow theory higher highs/lows https://doi.org/10.1111/0022-1082.00265"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {}
    overlays = []
