"""Backlog idea #439925 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_hyg_20_tqqq_ief; sp23_stock_bond_corr_regime_431824.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 439925
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_hyg_20_tqqq_ief; sp23_stock_bond_corr_regime_431824."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "TQQQ", "IEF", "QQQ", "TLT", "SPY", "SSO", "GLD", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'GLD', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 420}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
