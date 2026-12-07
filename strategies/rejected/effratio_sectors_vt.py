"""Backlog idea #657 (efficiency_trend). Generated from research/backlog.jsonl.

Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 657
    family = "efficiency_trend"
    description = "Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Kaufman, 'Trading Systems and Methods': efficiency ratio"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
