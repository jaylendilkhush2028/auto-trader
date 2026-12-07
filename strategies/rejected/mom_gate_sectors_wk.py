"""Backlog idea #289 (xs_momentum_trend_gate). Generated from research/backlog.jsonl.

Top 3 by 6-month return only while SPY is above its 200-day; else cash on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 289
    family = "xs_momentum_trend_gate"
    description = "Top 3 by 6-month return only while SPY is above its 200-day; else cash on the 9 SPDR sectors."
    source = "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016): avoid momentum in bear markets https://doi.org/10.1016/j.jfineco.2015.12.002"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'risky': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'freq': 'W'}
    overlays = []
