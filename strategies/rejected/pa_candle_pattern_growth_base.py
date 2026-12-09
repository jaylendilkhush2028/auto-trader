"""Backlog idea #12860 (candle_pattern). Generated from research/backlog.jsonl.

[10 Candlesticks] Engulfing, hammer/pin bar, inside-bar break or morning star in an uptrend; stop below the pattern, fixed hold. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12860
    family = "candle_pattern"
    description = "[10 Candlesticks] Engulfing, hammer/pin bar, inside-bar break or morning star in an uptrend; stop below the pattern, fixed hold. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published."
    source = "Nison, 'Japanese Candlestick Charting Techniques' (1991); Marshall, Young & Rose, 'Candlestick technical trading strategies' (JBF 2006: no value on DJIA) https://econpapers.repec.org/RePEc:eee:jbfina:v:30:y:2006:i:8:p:2303-2323"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {}
    overlays = []
