"""Backlog idea #2281 (regression_trend). Generated from research/backlog.jsonl.

Hold QQQ while its 60-day regression slope is positive with R-squared > 0.5
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2281
    family = "regression_trend"
    description = "Hold QQQ while its 60-day regression slope is positive with R-squared > 0.5"
    source = "Clenow, 'Stocks on the Move' (2015): regression-slope x R-squared momentum"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'n': 60, 'min_r2': 0.5}
    overlays = []
