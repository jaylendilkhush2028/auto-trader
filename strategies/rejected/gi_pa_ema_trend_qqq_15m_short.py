"""Backlog idea #13355 (intraday_pa_ema_trend, 15m bars). Generated from research/backlog.jsonl.

[14 200 EMA] Long while price is above a (rising) 200-bar EMA (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13355
    rule = 'pa_ema_trend'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[14 200 EMA] Long while price is above a (rising) 200-bar EMA (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007), EMA version https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
