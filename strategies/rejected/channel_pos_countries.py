"""Backlog idea #405 (channel_position). Generated from research/backlog.jsonl.

Exposure = position inside the 6-month high-low channel when in the upper half, weekly on 18 country ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 405
    family = "channel_position"
    description = "Exposure = position inside the 6-month high-low channel when in the upper half, weekly on 18 country ETFs."
    source = "Clenow, 'Following the Trend' (2013): channel position as exposure"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = []
