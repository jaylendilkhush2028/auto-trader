"""Backlog idea #41539 (intraday_gap_and_go, 1h bars). Generated from research/backlog.jsonl.

Gap and go: an opening gap whose first bar closes in the gap direction is traded with the gap to the close. QQQ on 5m bars, settings as published | slight adjustment: market QQQ -> TQQQ; 5m -> 1h bars.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 41539
    rule = 'gap_and_go'
    symbols = ['TQQQ']
    timeframe = '1h'
    flat_overnight = True
    params = {}
    description = 'Gap and go: an opening gap whose first bar closes in the gap direction is traded with the gap to the close. QQQ on 5m bars, settings as published | slight adjustment: market QQQ -> TQQQ; 5m -> 1h bars.'
    source = "Caporale & Plastun, 'Price gaps: Another market anomaly?' (2017); day-trading gap-and-go practice https://doi.org/10.1080/10293523.2017.1333563"
