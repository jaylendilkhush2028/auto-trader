"""Backlog idea #13358 (intraday_pa_adx_trend, 15m bars). Generated from research/backlog.jsonl.

[18 ADX] Long while ADX > 25 and +DI > -DI (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13358
    rule = 'pa_adx_trend'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[18 ADX] Long while ADX > 25 and +DI > -DI (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "Wilder, 'New Concepts in Technical Trading Systems' (1978)"
