"""Backlog idea #12692 (breakout_volume). Generated from research/backlog.jsonl.

[2 Breakout] Close above the n-bar high on 1.5x average volume, chandelier ATR stop. On SMH (daily), settings {'n': 55, 'atr_mult': 4.0}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12692
    family = "breakout_volume"
    description = "[2 Breakout] Close above the n-bar high on 1.5x average volume, chandelier ATR stop. On SMH (daily), settings {'n': 55, 'atr_mult': 4.0}."
    source = "Brock, Lakonishok & LeBaron (J. Finance 1992) trading-range break; volume confirmation per Blume, Easley & O'Hara, 'Market Statistics and Technical Analysis: The Role of Volume' (J. Finance 1994) https://doi.org/10.1111/j.1540-6261.1994.tb04424.x"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'n': 55, 'atr_mult': 4.0}
    overlays = []
