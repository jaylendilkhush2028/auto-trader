"""Backlog idea #754 (donchian). Generated from research/backlog.jsonl.

Short Turtle breakout: buy a 20-day high, sell a 10-day low (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 754
    family = "donchian"
    description = "Short Turtle breakout: buy a 20-day high, sell a 10-day low (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules https://doi.org/10.1016/j.jbankfin.2009.08.004"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {'entry': 20, 'exit': 10}
    overlays = ['vol_target']
