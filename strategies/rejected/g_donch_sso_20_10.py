"""Backlog idea #8308 (donchian). Generated from research/backlog.jsonl.

Buy SSO at a 20-day high, sell at a 10-day low
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8308
    family = "donchian"
    description = "Buy SSO at a 20-day high, sell at a 10-day low"
    source = "Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules https://doi.org/10.1016/j.jbankfin.2009.08.004"
    symbols = ["SSO"]
    trade_symbols = []
    params = {'entry': 20, 'exit': 10}
    overlays = []
