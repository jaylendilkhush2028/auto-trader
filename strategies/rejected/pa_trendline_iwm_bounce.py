"""Backlog idea #12723 (trendline). Generated from research/backlog.jsonl.

[4 Trendline] Lines through the last two confirmed swing points; trade the break of a falling line or a bounce off a rising one. On IWM (daily), settings {'mode': 'bounce'}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12723
    family = "trendline"
    description = "[4 Trendline] Lines through the last two confirmed swing points; trade the break of a falling line or a bounce off a rising one. On IWM (daily), settings {'mode': 'bounce'}."
    source = "Lo, Mamaysky & Wang, 'Foundations of Technical Analysis' (J. Finance 2000): algorithmic pattern detection https://doi.org/10.1111/0022-1082.00265"
    symbols = ["IWM"]
    trade_symbols = []
    params = {'mode': 'bounce'}
    overlays = []
