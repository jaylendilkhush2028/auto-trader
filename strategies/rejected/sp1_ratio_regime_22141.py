"""Backlog idea #22141 (ratio_regime). Generated from research/backlog.jsonl.

ratio_regime | sprint 1 (pairs_stat_arb) variation: drop overlay crash_vol.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 22141
    family = "ratio_regime"
    description = "ratio_regime | sprint 1 (pairs_stat_arb) variation: drop overlay crash_vol."
    source = "Sprint 1 variation of tested idea lap_9df0c40c52ab_ratio_regime (rule: ratio_regime)"
    symbols = ["XLI", "XLU", "SPY", "GLD"]
    trade_symbols = ["SPY", "GLD"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 250, 'risk_on': ['SPY'], 'risk_off': ['GLD']}
    overlays = []
