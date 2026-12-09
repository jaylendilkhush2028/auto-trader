"""Backlog idea #95385 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_21168; sp7_semivariance_regime_74420.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95385
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_21168; sp7_semivariance_regime_74420."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "SMH", "SHY"]
    trade_symbols = ["TQQQ", "SMH", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['SPY', 'SMH', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 42, 'lookback': 504, 'q': 0.75, 'mode': 'switch', 'target': 0.2, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': True}
    overlays = []
