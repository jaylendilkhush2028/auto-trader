"""Backlog idea #30 (efficiency_trend). Generated from research/backlog.jsonl.

Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative on a 10-ETF multi-asset set.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30
    family = "efficiency_trend"
    description = "Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative on a 10-ETF multi-asset set."
    source = "Kaufman, 'Trading Systems and Methods': efficiency ratio"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = []
