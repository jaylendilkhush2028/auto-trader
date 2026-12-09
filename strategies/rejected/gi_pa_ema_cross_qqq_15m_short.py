"""Backlog idea #13349 (intraday_pa_ema_cross, 15m bars). Generated from research/backlog.jsonl.

[13 EMA crossover] Long while the fast EMA is above the slow EMA (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13349
    rule = 'pa_ema_cross'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[13 EMA crossover] Long while the fast EMA is above the slow EMA (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = "Brock, Lakonishok & LeBaron, 'Simple Technical Trading Rules' (J. Finance 1992) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
