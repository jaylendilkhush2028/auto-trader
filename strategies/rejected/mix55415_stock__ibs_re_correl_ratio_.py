"""Backlog idea #55415 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_32571; sp1_ibs_reversion_20804; sp2_correlation_regime_35177; g_ratio_eem_spy_50_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55415
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_32571; sp1_ibs_reversion_20804; sp2_correlation_regime_35177; g_ratio_eem_spy_50_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "TQQQ", "SPY", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "GLD", "EEM"]
    trade_symbols = ["QQQ", "TLT", "TQQQ", "QLD", "GLD", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'TQQQ', 'SPY'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 9, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'TQQQ', 'SPY', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 504, 'q': 0.6, 'trend': 150, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'QLD', 'SHY'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
