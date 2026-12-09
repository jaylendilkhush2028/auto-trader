"""Backlog idea #13280 (intraday_pa_breakout_retest, 15m bars). Generated from research/backlog.jsonl.

[3 Retest] After a break of the n-bar high, buy the first pullback that holds the broken level (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13280
    rule = 'pa_breakout_retest'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[3 Retest] After a break of the n-bar high, buy the first pullback that holds the broken level (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "Osler (FRBNY 2000): broken resistance becomes support; Bulkowski, 'Encyclopedia of Chart Patterns' (throwbacks) https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf"
