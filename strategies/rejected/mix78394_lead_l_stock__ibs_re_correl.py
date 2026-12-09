"""Backlog idea #78394 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_22720; sp2_stock_bond_corr_regime_33221; auto57370_ibs_reversion; sp2_correlation_regime_35476.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78394
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_22720; sp2_stock_bond_corr_regime_33221; auto57370_ibs_reversion; sp2_correlation_regime_35476."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "XLK", "SHY", "TQQQ", "TLT", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    trade_symbols = ["TQQQ", "SHY", "XLK", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XHB', 'XLK', 'SHY', 'TQQQ'], 'params': {'leader': 'XHB', 'n': 202, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.131, 'exit': 0.99, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 21, 'lookback': 252, 'q': 0.6, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': True}
    overlays = []
