"""Backlog idea #16471 (intraday_pa_wyckoff, 1h bars). Generated from research/backlog.jsonl.

Wyckoff events on a trading range = the past n bars when that range is narrower than `width` ATR. (intraday bars, flat at the close) QQQ on 1h bars, settings {'event': 'spring', 'short': True}.
Why it might work: unusual volume against the price move shows large players absorbing supply or demand.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 16471
    rule = 'pa_wyckoff'
    symbols = ['QQQ']
    timeframe = '1h'
    flat_overnight = True
    params = {'event': 'spring', 'short': True}
    description = "Wyckoff events on a trading range = the past n bars when that range is narrower than `width` ATR. (intraday bars, flat at the close) QQQ on 1h bars, settings {'event': 'spring', 'short': True}."
    source = 'see docstring'
