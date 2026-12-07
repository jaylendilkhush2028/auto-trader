"""Backlog idea #538 (channel_position). Generated from research/backlog.jsonl.

Exposure = position inside the 6-month high-low channel when in the upper half, weekly on 8 bond ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 538
    family = "channel_position"
    description = "Exposure = position inside the 6-month high-low channel when in the upper half, weekly on 8 bond ETFs."
    source = "Clenow, 'Following the Trend' (2013): channel position as exposure"
    symbols = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB"]
    trade_symbols = []
    params = {}
    overlays = []
