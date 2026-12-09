"""Backlog idea #31329 (intraday_opening_drive, 1m bars). Generated from research/backlog.jsonl.

Opening drive: a strong one-way first half hour closing near its extreme is followed to the close. QQQ on 5m bars, settings as published | variation: 5m -> 1m bars.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 31329
    rule = 'opening_drive'
    symbols = ['QQQ']
    timeframe = '1m'
    flat_overnight = True
    params = {}
    description = 'Opening drive: a strong one-way first half hour closing near its extreme is followed to the close. QQQ on 5m bars, settings as published | variation: 5m -> 1m bars.'
    source = "Dalton, 'Mind Over Markets' (open types: open-drive)"
