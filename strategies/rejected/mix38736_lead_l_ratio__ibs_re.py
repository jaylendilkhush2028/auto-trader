"""Backlog idea #38736 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_21763; auto13780_ratio_regime; sp1_ibs_reversion_20350.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38736
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_21763; auto13780_ratio_regime; sp1_ibs_reversion_20350."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "SHY", "SPY", "EEM", "UPRO", "GLD"]
    trade_symbols = ["XLK", "SHY", "UPRO", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'UPRO', 'SHY', 'GLD'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 98, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.84, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
