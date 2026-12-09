"""Backlog idea #78319 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xli_xlu_50_qld_ief; sp2_stock_bond_corr_regime_33922; ix54722_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78319
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xli_xlu_50_qld_ief; sp2_stock_bond_corr_regime_33922; ix54722_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QLD", "IEF", "QQQ", "TLT", "SPY", "SSO", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QLD', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 200, 'freq': 'W'}, 'overlays': ['scale_out'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
