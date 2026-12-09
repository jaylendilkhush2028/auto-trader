"""Backlog idea #3240 (xs_momentum_trend_gate). Generated from research/backlog.jsonl.

Top 3 of the 9 sectors plus QQQ and SMH by 252-day return only while SPY is above its 200-day
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3240
    family = "xs_momentum_trend_gate"
    description = "Top 3 of the 9 sectors plus QQQ and SMH by 252-day return only while SPY is above its 200-day"
    source = "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016): avoid momentum in bear markets https://doi.org/10.1016/j.jfineco.2015.12.002"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH"]
    params = {'n': 252, 'top_k': 3, 'freq': 'M', 'risky': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SMH']}
    overlays = []
