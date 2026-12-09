"""Backlog idea #37634 (intraday_judas_swing, 15m bars). Generated from research/backlog.jsonl.

ICT Judas swing: fade a false early move - when the first half hour's push from the open reverses through the open, trade the reversal to the close, stop beyond the early extreme. SPY on 15m bars, settings {'window': 60, 'min_move': 0.003} | sprint 2 (price_action_smc) variation: SPY -> DIA.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 37634
    rule = 'judas_swing'
    symbols = ['DIA']
    timeframe = '15m'
    flat_overnight = True
    params = {'window': 60, 'min_move': 0.003}
    description = "ICT Judas swing: fade a false early move - when the first half hour's push from the open reverses through the open, trade the reversal to the close, stop beyond the early extreme. SPY on 15m bars, settings {'window': 60, 'min_move': 0.003} | sprint 2 (price_action_smc) variation: SPY -> DIA."
    source = "ICT (Michael Huddleston) public mentorship material; mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/unicorn/"
