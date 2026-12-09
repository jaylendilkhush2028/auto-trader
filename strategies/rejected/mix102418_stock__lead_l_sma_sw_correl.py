"""Backlog idea #102418 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp8_stock_bond_corr_regime_89646; sp1_lead_lag_22710; sp6_sma_switch_62426; sp2_correlation_regime_34690.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 102418
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp8_stock_bond_corr_regime_89646; sp1_lead_lag_22710; sp6_sma_switch_62426; sp2_correlation_regime_34690."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "XLK", "IEF", "SMH", "GLD", "LQD", "TQQQ", "SHY", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QQQ", "TLT", "XLK", "IEF", "SMH", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK', 'IEF', 'SMH', 'GLD'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 6, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SHY', 'TQQQ', 'GLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 9, 'lookback': 189, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
