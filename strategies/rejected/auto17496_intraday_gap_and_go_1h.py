"""Backlog idea #17496 (intraday_gap_and_go, 1h bars). Generated from research/backlog.jsonl.

Gap and go: an opening gap whose first bar closes in the gap direction is traded with the gap to the close. QQQ on 30m bars, settings as published | variation: 30m -> 1h bars.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17496
    rule = 'gap_and_go'
    symbols = ['QQQ']
    timeframe = '1h'
    flat_overnight = True
    params = {}
    description = 'Gap and go: an opening gap whose first bar closes in the gap direction is traded with the gap to the close. QQQ on 30m bars, settings as published | variation: 30m -> 1h bars.'
    source = "Caporale & Plastun, 'Price gaps: Another market anomaly?' (2017); day-trading gap-and-go practice https://doi.org/10.1080/10293523.2017.1333563"
