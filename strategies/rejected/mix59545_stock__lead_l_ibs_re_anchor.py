"""Backlog idea #59545 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_34172; sp1_lead_lag_23876; auto53564_ibs_reversion; sp2_anchor_52w_38152.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59545
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_34172; sp1_lead_lag_23876; auto53564_ibs_reversion; sp2_anchor_52w_38152."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "QQQ", "TQQQ", "HYG", "SHY", "SPY", "IWM"]
    trade_symbols = ["XLK", "TLT", "QQQ", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'QQQ', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 10, 'trend': 188}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 75, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.56, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ', 'TLT'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'window': 378, 'hist': 'all', 'beta': 0.0, 'mode': 'rank', 'freq': 'W', 'lookback': 504, 'q': 0.3}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
