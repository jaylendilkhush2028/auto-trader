"""Backlog idea #402 (regression_trend). Generated from research/backlog.jsonl.

Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 on 18 country ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 402
    family = "regression_trend"
    description = "Hold while the 90-day log-price regression slope is positive with R-squared > 0.5 on 18 country ETFs."
    source = "Clenow, 'Stocks on the Move' (2015): regression-slope x R-squared momentum"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = []
