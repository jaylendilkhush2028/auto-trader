"""Backlog idea #496 (donchian). Generated from research/backlog.jsonl.

Turtle breakout: buy a 55-day high, sell a 20-day low on 8 bond ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 496
    family = "donchian"
    description = "Turtle breakout: buy a 55-day high, sell a 20-day low on 8 bond ETFs."
    source = "Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules https://doi.org/10.1016/j.jbankfin.2009.08.004"
    symbols = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB"]
    trade_symbols = []
    params = {}
    overlays = []
