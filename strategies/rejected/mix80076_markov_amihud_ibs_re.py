"""Backlog idea #80076 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_markov_chain_25858; auto57793_amihud_regime; sp1_ibs_reversion_19769.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80076
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_markov_chain_25858; auto57793_amihud_regime; sp1_ibs_reversion_19769."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "DIA", "UPRO"]
    trade_symbols = ["TQQQ", "UPRO"]
    params = {'parts': [{'family': 'markov_chain', 'symbols': ['TQQQ'], 'params': {'thr': 0.44}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['DIA', 'UPRO'], 'params': {'gauge': 'DIA', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 21, 'lookback': 756, 'q': 0.9, 'mode': 'rebound', 'trend': 50, 'freq': 'W', 'fast': 10}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.18, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
