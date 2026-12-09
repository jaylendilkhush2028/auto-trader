"""Backlog idea #55345 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_20228; auto53533_stock_bond_corr_regime; sp2_grid_ladder_36134; sp4_lead_lag_44134.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55345
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_20228; auto53533_stock_bond_corr_regime; sp2_grid_ladder_36134; sp4_lead_lag_44134."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "QQQ", "TLT", "SPY", "SSO", "SHY", "IEF", "TQQQ", "HYG", "XLK"]
    trade_symbols = ["QLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.2, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'SHY', 'IEF', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 21, 'trend': 400}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'grid_ladder', 'symbols': ['TQQQ'], 'params': {'step': 0.01, 'levels': 2}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'SSO', 'QQQ', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
