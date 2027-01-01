"""Backlog idea #434840 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix374749_stock_bond_corr_regime; ix372974_ibs_reversion; ix371121_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434840
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix374749_stock_bond_corr_regime; ix372974_ibs_reversion; ix371121_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "SSO", "QLD", "SMH", "LQD", "QQQ", "SHY", "TQQQ"]
    trade_symbols = ["QLD", "TLT", "SMH", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SSO', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 12, 'trend': 375}, 'overlays': ['crash_vol', 'kelly'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['atr_filter'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
