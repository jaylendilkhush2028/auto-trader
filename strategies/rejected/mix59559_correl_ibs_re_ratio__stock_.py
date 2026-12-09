"""Backlog idea #59559 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp2_correlation_regime_35017; sp1_ibs_reversion_20475; g_ratio_xrt_xlp_50_upro_ief; sp2_stock_bond_corr_regime_33045.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59559
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp2_correlation_regime_35017; sp1_ibs_reversion_20475; g_ratio_xrt_xlp_50_upro_ief; sp2_stock_bond_corr_regime_33045."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "UPRO", "TQQQ", "XRT", "IEF", "TLT"]
    trade_symbols = ["UPRO", "TQQQ", "IEF", "XLK", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 10, 'lookback': 126, 'q': 0.63, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'UPRO', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 10, 'trend': 225}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
