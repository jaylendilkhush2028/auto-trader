"""Backlog idea #98 (channel_position). Generated from research/backlog.jsonl.

Exposure = position inside the 6-month high-low channel when in the upper half, weekly (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 98
    family = "channel_position"
    description = "Exposure = position inside the 6-month high-low channel when in the upper half, weekly (positions sized to 10% target volatility) on a 10-ETF multi-asset set."
    source = "Clenow, 'Following the Trend' (2013): channel position as exposure"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
