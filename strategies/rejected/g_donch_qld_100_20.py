"""Backlog idea #8435 (donchian). Generated from research/backlog.jsonl.

Buy QLD at a 100-day high, sell at a 20-day low
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8435
    family = "donchian"
    description = "Buy QLD at a 100-day high, sell at a 20-day low"
    source = "Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules https://doi.org/10.1016/j.jbankfin.2009.08.004"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 100, 'exit': 20}
    overlays = []
