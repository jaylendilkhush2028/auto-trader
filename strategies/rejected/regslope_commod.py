"""Backlog idea #451 (regression_trend). Generated from research/backlog.jsonl.

Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 on 6 commodity ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 451
    family = "regression_trend"
    description = "Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 on 6 commodity ETFs."
    source = "Clenow, 'Stocks on the Move' (2015): regression-slope x R-squared momentum"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    trade_symbols = []
    params = {}
    overlays = []
