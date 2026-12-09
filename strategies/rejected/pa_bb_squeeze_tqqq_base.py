"""Backlog idea #13011 (bb_squeeze). Generated from research/backlog.jsonl.

[36 Bollinger squeeze] Band width in its lowest 20% recently, then a close outside the band; exit at the middle band. On TQQQ (daily), settings as published.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13011
    family = "bb_squeeze"
    description = "[36 Bollinger squeeze] Band width in its lowest 20% recently, then a close outside the band; exit at the middle band. On TQQQ (daily), settings as published."
    source = "Bollinger, 'Bollinger on Bollinger Bands' (2001); Carter, 'Mastering the Trade' (TTM squeeze)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {}
    overlays = []
