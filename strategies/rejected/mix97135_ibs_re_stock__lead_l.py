"""Backlog idea #97135 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20831; sp8_stock_bond_corr_regime_88735; auto53483_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97135
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20831; sp8_stock_bond_corr_regime_88735; auto53483_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "TLT", "HYG", "QQQ", "SHY", "SPY", "IEF"]
    trade_symbols = ["TQQQ", "XLK", "TLT", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 13, 'trend': 131}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
