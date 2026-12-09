"""Backlog idea #13394 (intraday_pa_bb_squeeze, 15m bars). Generated from research/backlog.jsonl.

[36 Bollinger squeeze] Band width in its lowest 20% recently, then a close outside the band; exit at the middle band (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13394
    rule = 'pa_bb_squeeze'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[36 Bollinger squeeze] Band width in its lowest 20% recently, then a close outside the band; exit at the middle band (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "Bollinger, 'Bollinger on Bollinger Bands' (2001); Carter, 'Mastering the Trade' (TTM squeeze)"
