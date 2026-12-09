"""Backlog idea #13274 (intraday_pa_breakout_volume, 15m bars). Generated from research/backlog.jsonl.

[2 Breakout] Close above the n-bar high on 1.5x average volume, chandelier ATR stop (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13274
    rule = 'pa_breakout_volume'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[2 Breakout] Close above the n-bar high on 1.5x average volume, chandelier ATR stop (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "Brock, Lakonishok & LeBaron (J. Finance 1992) trading-range break; volume confirmation per Blume, Easley & O'Hara, 'Market Statistics and Technical Analysis: The Role of Volume' (J. Finance 1994) https://doi.org/10.1111/j.1540-6261.1994.tb04424.x"
