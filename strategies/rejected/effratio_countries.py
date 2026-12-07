"""Backlog idea #403 (efficiency_trend). Generated from research/backlog.jsonl.

Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative on 18 country ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 403
    family = "efficiency_trend"
    description = "Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative on 18 country ETFs."
    source = "Kaufman, 'Trading Systems and Methods': efficiency ratio"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = []
