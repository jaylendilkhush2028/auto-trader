"""Backlog idea #12731 (trendline). Generated from research/backlog.jsonl.

[4 Trendline] Lines through the last two confirmed swing points; trade the break of a falling line or a bounce off a rising one. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12731
    family = "trendline"
    description = "[4 Trendline] Lines through the last two confirmed swing points; trade the break of a falling line or a bounce off a rising one. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published."
    source = "Lo, Mamaysky & Wang, 'Foundations of Technical Analysis' (J. Finance 2000): algorithmic pattern detection https://doi.org/10.1111/0022-1082.00265"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {}
    overlays = []
