"""Backlog idea #216304 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> IEF; TQQQ -> UPRO.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216304
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> IEF; TQQQ -> UPRO."
    source = "Sprint 18 variation of tested idea lap_1ff913ae5427_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "TQQQ", "IEF", "UPRO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'long_n': 198}
    overlays = ['crash_vol', 'atr_size']
