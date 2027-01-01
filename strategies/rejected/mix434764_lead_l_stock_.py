"""Backlog idea #434764 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_20_tqqq_shy; sp23_stock_bond_corr_regime_431944.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434764
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_20_tqqq_shy; sp23_stock_bond_corr_regime_431944."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "QQQ", "TLT", "SPY", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'TQQQ', 'SPY', 'IEF'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 9, 'trend': 200}, 'overlays': ['crash_vol', 'scale_out', 'market_trend'], 'trade_symbols': ['QQQ', 'TLT', 'TQQQ']}], 'risk_parity': False}
    overlays = []
