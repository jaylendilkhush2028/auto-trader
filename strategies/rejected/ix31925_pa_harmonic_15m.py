"""Backlog idea #31925 (intraday_pa_harmonic, 15m bars). Generated from research/backlog.jsonl.

Harmonic patterns (Carney): gartley, bat, butterfly, crab, cypher and abcd. From the newest confirmed (intraday bars, flat at the close) SPY on 15m bars, settings {'pattern': 'abcd', 'short': True} | common idea: market SPY -> DIA.
Why it might work: chart patterns mark where many traders place orders and stops, so breaks of those levels can run.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 31925
    rule = 'pa_harmonic'
    symbols = ['DIA']
    timeframe = '15m'
    flat_overnight = True
    params = {'pattern': 'abcd', 'short': True}
    description = "Harmonic patterns (Carney): gartley, bat, butterfly, crab, cypher and abcd. From the newest confirmed (intraday bars, flat at the close) SPY on 15m bars, settings {'pattern': 'abcd', 'short': True} | common idea: market SPY -> DIA."
    source = 'see docstring'
