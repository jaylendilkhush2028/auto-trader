"""Backlog idea #39509 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32915; sp1_ibs_reversion_19610; sp1_lead_lag_22421.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39509
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32915; sp1_ibs_reversion_19610; sp1_lead_lag_22421."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "SSO", "SPY", "QLD", "SMH", "HYG", "XLK", "GLD", "TQQQ"]
    trade_symbols = ["QQQ", "IEF", "QLD", "SMH", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'SSO', 'SPY', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'IEF', 'n': 15, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF', 'QLD']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.98, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
