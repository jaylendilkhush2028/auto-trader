"""Backlog idea #83459 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto57725_ibs_reversion; sp1_ratio_regime_22623; sp2_stock_bond_corr_regime_33221 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83459
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto57725_ibs_reversion; sp1_ratio_regime_22623; sp2_stock_bond_corr_regime_33221 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLI", "XLU", "QQQ", "TLT", "IWM", "TQQQ", "XLK", "SPY"]
    trade_symbols = ["QLD", "TQQQ", "TLT", "XLK"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'IWM', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 150}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
