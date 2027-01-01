"""Backlog idea #434750 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix378188_stock_bond_corr_regime; ix376423_correlation_regime; g_lead_lqd_20_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434750
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix378188_stock_bond_corr_regime; ix376423_correlation_regime; g_lead_lqd_20_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "IEF", "QLD", "LQD", "TQQQ", "SHY"]
    trade_symbols = ["QQQ", "TLT", "UPRO", "QLD", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'UPRO'], 'params': {'eq': 'UPRO', 'bond': 'TLT', 'n': 14, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'GLD', 'IEF', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 5, 'lookback': 252, 'q': 0.6, 'trend': 200, 'freq': 'W'}, 'overlays': ['scale_out', 'market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
