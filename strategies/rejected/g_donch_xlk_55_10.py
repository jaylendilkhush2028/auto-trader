"""Backlog idea #2648 (donchian). Generated from research/backlog.jsonl.

Buy XLK at a 55-day high, sell at a 10-day low
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2648
    family = "donchian"
    description = "Buy XLK at a 55-day high, sell at a 10-day low"
    source = "Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules https://doi.org/10.1016/j.jbankfin.2009.08.004"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'entry': 55, 'exit': 10}
    overlays = []
