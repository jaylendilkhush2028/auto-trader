"""Backlog idea #383642 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | slight adjustment: + chandelier exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 383642
    family = "sma_switch"
    description = "sma_switch | slight adjustment: + chandelier exit."
    source = "Sprint 9 variation of tested idea lap_73a8daa981c0_sma_switch (rule: sma_switch)"
    symbols = ["SPY", "TQQQ", "GLD", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'on': 'SPY', 'n': 84, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}
    overlays = ['chandelier']
