"""Backlog idea #12880 (rsi_divergence). Generated from research/backlog.jsonl.

[12 RSI divergence] Lower swing low with a higher RSI low (below 40); exit on RSI > 60. On SMH (daily), settings {'k': 5, 'lookback': 60}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12880
    family = "rsi_divergence"
    description = "[12 RSI divergence] Lower swing low with a higher RSI low (below 40); exit on RSI > 60. On SMH (daily), settings {'k': 5, 'lookback': 60}."
    source = "Wilder, 'New Concepts in Technical Trading Systems' (1978); divergence per Murphy, 'Technical Analysis of the Financial Markets'"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'k': 5, 'lookback': 60}
    overlays = []
