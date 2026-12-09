"""Backlog idea #97094 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix50738_ibs_reversion; ix86462_volume_reversal.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97094
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix50738_ibs_reversion; ix86462_volume_reversal."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.84, 'max_hold': 9, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['SPY', 'TQQQ', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'k': 5, 'vol_n': 160, 'hi': 1.2, 'lo': 0.9, 'move': 0.01, 'mode': 'filter', 'hold': 10, 'trend': 200, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
