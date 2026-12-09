"""Backlog idea #12882 (rsi_divergence). Generated from research/backlog.jsonl.

[12 RSI divergence] Lower swing low with a higher RSI low (below 40); exit on RSI > 60. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12882
    family = "rsi_divergence"
    description = "[12 RSI divergence] Lower swing low with a higher RSI low (below 40); exit on RSI > 60. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published."
    source = "Wilder, 'New Concepts in Technical Trading Systems' (1978); divergence per Murphy, 'Technical Analysis of the Financial Markets'"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {}
    overlays = []
