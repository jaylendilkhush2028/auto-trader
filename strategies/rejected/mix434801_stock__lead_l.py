"""Backlog idea #434801 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp23_stock_bond_corr_regime_431681; g_lead_lqd_20_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434801
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp23_stock_bond_corr_regime_431681; g_lead_lqd_20_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "SMH", "LQD", "TQQQ", "SHY"]
    trade_symbols = ["SMH", "TLT", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 21, 'trend': 240}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
