"""Backlog idea #434826 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431834; g_lead_lqd_20_tqqq_shy; ix374788_inflation_surge_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434826
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431834; g_lead_lqd_20_tqqq_shy; ix374788_inflation_surge_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "IEF", "LQD", "TQQQ", "SHY", "TIP", "DBC", "QLD", "XLB"]
    trade_symbols = ["SSO", "IEF", "TQQQ", "SHY", "QLD", "XLB"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'IEF'], 'params': {'eq': 'SSO', 'bond': 'IEF', 'n': 26}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'DBC', 'QLD', 'XLB'], 'params': {'gauge': 'both', 'growth': 'QLD', 'hedge': 'XLB', 'n': 252, 'signal': 'ret', 'thr': 0.04, 'lookback': 504, 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLB']}], 'risk_parity': False}
    overlays = []
