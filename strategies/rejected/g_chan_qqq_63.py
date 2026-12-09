"""Backlog idea #2135 (channel_position). Generated from research/backlog.jsonl.

QQQ exposure = position in its 63-day high-low channel when in the upper half, weekly
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2135
    family = "channel_position"
    description = "QQQ exposure = position in its 63-day high-low channel when in the upper half, weekly"
    source = "Clenow, 'Following the Trend' (2013): channel position as exposure"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'n': 63}
    overlays = []
