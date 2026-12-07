"""Backlog idea #535 (regression_trend). Generated from research/backlog.jsonl.

Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 535
    family = "regression_trend"
    description = "Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Clenow, 'Stocks on the Move' (2015): regression-slope x R-squared momentum"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
