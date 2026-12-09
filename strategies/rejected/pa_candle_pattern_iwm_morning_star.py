"""Backlog idea #12857 (candle_pattern). Generated from research/backlog.jsonl.

[10 Candlesticks] Engulfing, hammer/pin bar, inside-bar break or morning star in an uptrend; stop below the pattern, fixed hold. On IWM (daily), settings {'pattern': 'morning_star'}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12857
    family = "candle_pattern"
    description = "[10 Candlesticks] Engulfing, hammer/pin bar, inside-bar break or morning star in an uptrend; stop below the pattern, fixed hold. On IWM (daily), settings {'pattern': 'morning_star'}."
    source = "Nison, 'Japanese Candlestick Charting Techniques' (1991); Marshall, Young & Rose, 'Candlestick technical trading strategies' (JBF 2006: no value on DJIA) https://econpapers.repec.org/RePEc:eee:jbfina:v:30:y:2006:i:8:p:2303-2323"
    symbols = ["IWM"]
    trade_symbols = []
    params = {'pattern': 'morning_star'}
    overlays = []
