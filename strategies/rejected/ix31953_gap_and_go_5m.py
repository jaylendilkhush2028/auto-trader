"""Backlog idea #31953 (intraday_gap_and_go, 5m bars). Generated from research/backlog.jsonl.

Gap and go: an opening gap whose first bar closes in the gap direction is traded with the gap to the close. SPY on 5m bars, settings as published | common idea: market SPY -> XLK.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 31953
    rule = 'gap_and_go'
    symbols = ['XLK']
    timeframe = '5m'
    flat_overnight = True
    params = {}
    description = 'Gap and go: an opening gap whose first bar closes in the gap direction is traded with the gap to the close. SPY on 5m bars, settings as published | common idea: market SPY -> XLK.'
    source = "Caporale & Plastun, 'Price gaps: Another market anomaly?' (2017); day-trading gap-and-go practice https://doi.org/10.1080/10293523.2017.1333563"
