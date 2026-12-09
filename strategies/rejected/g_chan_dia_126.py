"""Backlog idea #2616 (channel_position). Generated from research/backlog.jsonl.

DIA exposure = position in its 126-day high-low channel when in the upper half, weekly
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2616
    family = "channel_position"
    description = "DIA exposure = position in its 126-day high-low channel when in the upper half, weekly"
    source = "Clenow, 'Following the Trend' (2013): channel position as exposure"
    symbols = ["DIA"]
    trade_symbols = []
    params = {'n': 126}
    overlays = []
