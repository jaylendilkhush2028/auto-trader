"""Backlog idea #16520 (intraday_opening_drive, 30m bars). Generated from research/backlog.jsonl.

Opening drive: a strong one-way first half hour closing near its extreme is followed to the close. SPY on 30m bars, settings as published.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 16520
    rule = 'opening_drive'
    symbols = ['SPY']
    timeframe = '30m'
    flat_overnight = True
    params = {}
    description = 'Opening drive: a strong one-way first half hour closing near its extreme is followed to the close. SPY on 30m bars, settings as published.'
    source = "Dalton, 'Mind Over Markets' (open types: open-drive)"
