"""Backlog idea #454 (channel_position). Generated from research/backlog.jsonl.

Exposure = position inside the 6-month high-low channel when in the upper half, weekly on 6 commodity ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 454
    family = "channel_position"
    description = "Exposure = position inside the 6-month high-low channel when in the upper half, weekly on 6 commodity ETFs."
    source = "Clenow, 'Following the Trend' (2013): channel position as exposure"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    trade_symbols = []
    params = {}
    overlays = []
