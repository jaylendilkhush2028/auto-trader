"""Backlog idea #729 (donchian). Generated from research/backlog.jsonl.

Short Turtle breakout: buy a 20-day high, sell a 10-day low on 8 bond ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 729
    family = "donchian"
    description = "Short Turtle breakout: buy a 20-day high, sell a 10-day low on 8 bond ETFs."
    source = "Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules https://doi.org/10.1016/j.jbankfin.2009.08.004"
    symbols = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB"]
    trade_symbols = []
    params = {'entry': 20, 'exit': 10}
    overlays = []
