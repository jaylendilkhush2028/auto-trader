"""Backlog idea #430069 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_smh_spy_50_upro_shy; ix372900_lead_lag; ix373018_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430069
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_smh_spy_50_upro_shy; ix372900_lead_lag; ix373018_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "UPRO", "SHY", "LQD", "QQQ", "IEF", "DIA", "TQQQ", "TLT"]
    trade_symbols = ["UPRO", "SHY", "TQQQ", "TLT", "QQQ", "DIA"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'UPRO', 'SHY'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'SHY', 'DIA', 'TQQQ', 'TLT'], 'params': {'leader': 'LQD', 'n': 202, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'DIA', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 10, 'trend': 128}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
