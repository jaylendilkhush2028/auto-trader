"""Backlog idea #2167 (donchian). Generated from research/backlog.jsonl.

Buy SPY at a 200-day high, sell at a 50-day low
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2167
    family = "donchian"
    description = "Buy SPY at a 200-day high, sell at a 50-day low"
    source = "Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules https://doi.org/10.1016/j.jbankfin.2009.08.004"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'entry': 200, 'exit': 50}
    overlays = []
