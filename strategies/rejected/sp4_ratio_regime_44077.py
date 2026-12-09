"""Backlog idea #44911 (ratio_regime). Generated from research/backlog.jsonl.

ratio_regime | sprint 4 (pairs_stat_arb) variation: SPY -> TQQQ.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44911
    family = "ratio_regime"
    description = "ratio_regime | sprint 4 (pairs_stat_arb) variation: SPY -> TQQQ."
    source = "Sprint 4 variation of tested idea lap_9df0c40c52ab_ratio_regime (rule: ratio_regime)"
    symbols = ["XLI", "XLU", "SPY", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 250, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
