"""Backlog idea #13337 (intraday_pa_macd_cross, 15m bars). Generated from research/backlog.jsonl.

[11 MACD] Signal-line crossover (optionally only above zero), long/short (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13337
    rule = 'pa_macd_cross'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[11 MACD] Signal-line crossover (optionally only above zero), long/short (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = "Appel, 'Technical Analysis: Power Tools for Active Investors' (2005); Chong & Ng (Applied Economics Letters 2008) https://doi.org/10.1080/13504850600993598"
