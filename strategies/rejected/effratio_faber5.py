"""Backlog idea #206 (efficiency_trend). Generated from research/backlog.jsonl.

Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative on Faber's 5 asset classes.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 206
    family = "efficiency_trend"
    description = "Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative on Faber's 5 asset classes."
    source = "Kaufman, 'Trading Systems and Methods': efficiency ratio"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC"]
    trade_symbols = []
    params = {}
    overlays = []
