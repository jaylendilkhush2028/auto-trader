"""Backlog idea #38757 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_32598; sp1_lead_lag_23177.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38757
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_32598; sp1_lead_lag_23177."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "IEF", "QLD", "LQD", "SHY", "SMH"]
    trade_symbols = ["QLD", "TLT", "SMH", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 10, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'SMH'], 'params': {'leader': 'LQD', 'n': 176, 'risk_on': ['SMH'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': True}
    overlays = []
