"""Backlog idea #531 (donchian). Generated from research/backlog.jsonl.

Turtle breakout: buy a 55-day high, sell a 20-day low (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 531
    family = "donchian"
    description = "Turtle breakout: buy a 55-day high, sell a 20-day low (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules https://doi.org/10.1016/j.jbankfin.2009.08.004"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
