"""Backlog idea #81743 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_34161; sp1_ibs_reversion_19608; sp1_ratio_regime_22871 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81743
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_34161; sp1_ibs_reversion_19608; sp1_ratio_regime_22871 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "GLD", "IEF", "SPY", "TQQQ", "QLD", "XLI", "XLU", "XLK", "SHY"]
    trade_symbols = ["QQQ", "TLT", "GLD", "IEF", "SPY", "TQQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'GLD', 'IEF', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'SHY', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = ['crash_vol']
