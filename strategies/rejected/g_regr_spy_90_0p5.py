"""Backlog idea #2133 (regression_trend). Generated from research/backlog.jsonl.

Hold SPY while its 90-day regression slope is positive with R-squared > 0.5
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2133
    family = "regression_trend"
    description = "Hold SPY while its 90-day regression slope is positive with R-squared > 0.5"
    source = "Clenow, 'Stocks on the Move' (2015): regression-slope x R-squared momentum"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'n': 90, 'min_r2': 0.5}
    overlays = []
