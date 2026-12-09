"""Backlog idea #16450 (intraday_pa_harmonic, 15m bars). Generated from research/backlog.jsonl.

Harmonic patterns (Carney): gartley, bat, butterfly, crab, cypher and abcd. From the newest confirmed (intraday bars, flat at the close) QQQ on 15m bars, settings {'pattern': 'abcd', 'short': True}.
Why it might work: chart patterns mark where many traders place orders and stops, so breaks of those levels can run.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 16450
    rule = 'pa_harmonic'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'pattern': 'abcd', 'short': True}
    description = "Harmonic patterns (Carney): gartley, bat, butterfly, crab, cypher and abcd. From the newest confirmed (intraday bars, flat at the close) QQQ on 15m bars, settings {'pattern': 'abcd', 'short': True}."
    source = 'see docstring'
