"""Backlog idea #12929 (adx_trend). Generated from research/backlog.jsonl.

[18 ADX] Long while ADX > 25 and +DI > -DI. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12929
    family = "adx_trend"
    description = "[18 ADX] Long while ADX > 25 and +DI > -DI. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published."
    source = "Wilder, 'New Concepts in Technical Trading Systems' (1978)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {}
    overlays = []
