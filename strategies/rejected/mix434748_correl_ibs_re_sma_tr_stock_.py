"""Backlog idea #434748 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix376430_correlation_regime; sp10_ibs_reversion_115959; g_sma_qld_200_w; sp23_stock_bond_corr_regime_431680.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434748
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix376430_correlation_regime; sp10_ibs_reversion_115959; g_sma_qld_200_w; sp23_stock_bond_corr_regime_431680."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "QQQ", "GLD", "TQQQ", "QLD", "TLT", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "SMH", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'QQQ', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 7, 'lookback': 1210, 'q': 0.6, 'trend': 200, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_trend', 'symbols': ['QLD'], 'params': {'n': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 21, 'trend': 150}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': False}
    overlays = []
