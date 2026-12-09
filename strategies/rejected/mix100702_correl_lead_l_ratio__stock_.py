"""Backlog idea #100702 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp5_correlation_regime_50229; auto13813_lead_lag; g_ratio_xli_xlu_50_tqqq_ief; sp8_stock_bond_corr_regime_89574.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100702
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp5_correlation_regime_50229; auto13813_lead_lag; g_ratio_xli_xlu_50_tqqq_ief; sp8_stock_bond_corr_regime_89574."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "TQQQ", "LQD", "IEF", "QQQ", "TLT"]
    trade_symbols = ["TQQQ", "SHY", "IEF", "QQQ", "TLT", "XLK"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 9, 'lookback': 126, 'q': 0.693, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 8, 'trend': 280}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
