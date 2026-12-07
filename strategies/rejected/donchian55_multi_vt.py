"""Backlog idea #91 (donchian). Generated from research/backlog.jsonl.

Turtle breakout: buy a 55-day high, sell a 20-day low (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 91
    family = "donchian"
    description = "Turtle breakout: buy a 55-day high, sell a 20-day low (positions sized to 10% target volatility) on a 10-ETF multi-asset set."
    source = "Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules https://doi.org/10.1016/j.jbankfin.2009.08.004"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
