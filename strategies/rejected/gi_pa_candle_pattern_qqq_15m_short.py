"""Backlog idea #13331 (intraday_pa_candle_pattern, 15m bars). Generated from research/backlog.jsonl.

[10 Candlesticks] Engulfing, hammer/pin bar, inside-bar break or morning star in an uptrend; stop below the pattern, fixed hold (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13331
    rule = 'pa_candle_pattern'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[10 Candlesticks] Engulfing, hammer/pin bar, inside-bar break or morning star in an uptrend; stop below the pattern, fixed hold (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = "Nison, 'Japanese Candlestick Charting Techniques' (1991); Marshall, Young & Rose, 'Candlestick technical trading strategies' (JBF 2006: no value on DJIA) https://econpapers.repec.org/RePEc:eee:jbfina:v:30:y:2006:i:8:p:2303-2323"
