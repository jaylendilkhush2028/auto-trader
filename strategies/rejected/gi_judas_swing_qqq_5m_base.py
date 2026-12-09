"""Backlog idea #13128 (intraday_judas_swing, 5m bars). Generated from research/backlog.jsonl.

ICT Judas swing: fade a false early move - when the first half hour's push from the open reverses through the open, trade the reversal to the close, stop beyond the early extreme. QQQ on 5m bars, settings as published.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13128
    rule = 'judas_swing'
    symbols = ['QQQ']
    timeframe = '5m'
    flat_overnight = True
    params = {}
    description = "ICT Judas swing: fade a false early move - when the first half hour's push from the open reverses through the open, trade the reversal to the close, stop beyond the early extreme. QQQ on 5m bars, settings as published."
    source = "ICT (Michael Huddleston) public mentorship material; mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/unicorn/"
