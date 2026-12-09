"""Backlog idea #13370 (intraday_pa_supertrend, 15m bars). Generated from research/backlog.jsonl.

[20 Supertrend] ATR(10) x 3 trailing band; long while the trend is up (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13370
    rule = 'pa_supertrend'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[20 Supertrend] ATR(10) x 3 trailing band; long while the trend is up (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "Olivier Seban Supertrend; QuantifiedStrategies 'The Supertrend Indicator Backtested' https://quantifiedstrategies.substack.com/p/the-supertrend-indicator-backtested"
