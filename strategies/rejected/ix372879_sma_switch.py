"""Backlog idea #372879 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: n 105 -> 168.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372879
    family = "sma_switch"
    description = "sma_switch | slight adjustment: n 105 -> 168."
    source = "Sprint 18 variation of tested idea lap_73a8daa981c0_sma_switch (rule: sma_switch)"
    symbols = ["SPY", "TQQQ", "GLD", "IEF", "SMH"]
    trade_symbols = ["SMH", "IEF"]
    params = {'on': 'SPY', 'n': 168, 'risk_on': ['SMH'], 'risk_off': ['IEF']}
    overlays = ['vol_target']
