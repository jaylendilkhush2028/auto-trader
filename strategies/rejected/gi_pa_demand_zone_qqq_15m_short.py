"""Backlog idea #13295 (intraday_pa_demand_zone, 15m bars). Generated from research/backlog.jsonl.

[5 Supply/demand] Quiet base bar + strong move bar marks a zone; buy the first return into a fresh zone (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13295
    rule = 'pa_demand_zone'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[5 Supply/demand] Quiet base bar + strong move bar marks a zone; buy the first return into a fresh zone (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = 'Sam Seiden supply/demand method (Online Trading Academy); Osler (2000) order clustering https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf'
