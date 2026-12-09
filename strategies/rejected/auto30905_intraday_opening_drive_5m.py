"""Backlog idea #30905 (intraday_opening_drive, 5m bars). Generated from research/backlog.jsonl.

Opening drive: a strong one-way first half hour closing near its extreme is followed to the close. SPY on 5m bars, settings as published | variation: UPRO -> TQQQ.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 30905
    rule = 'opening_drive'
    symbols = ['TQQQ']
    timeframe = '5m'
    flat_overnight = True
    params = {}
    description = 'Opening drive: a strong one-way first half hour closing near its extreme is followed to the close. SPY on 5m bars, settings as published | variation: UPRO -> TQQQ.'
    source = "Dalton, 'Mind Over Markets' (open types: open-drive)"
