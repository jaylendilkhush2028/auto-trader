"""Backlog idea #447 (donchian). Generated from research/backlog.jsonl.

Turtle breakout: buy a 55-day high, sell a 20-day low on 6 commodity ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 447
    family = "donchian"
    description = "Turtle breakout: buy a 55-day high, sell a 20-day low on 6 commodity ETFs."
    source = "Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules https://doi.org/10.1016/j.jbankfin.2009.08.004"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    trade_symbols = []
    params = {}
    overlays = []
