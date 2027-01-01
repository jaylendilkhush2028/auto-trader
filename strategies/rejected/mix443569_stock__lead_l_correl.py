"""Backlog idea #443569 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431737; ix383452_lead_lag; ix376475_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 443569
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431737; ix383452_lead_lag; ix376475_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "TQQQ", "LQD", "QQQ", "SHY", "IEF", "XLY", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "SPY", "QLD"]
    trade_symbols = ["XLK", "TLT", "TQQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 160}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IEF', 'XLY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 59, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 12, 'lookback': 315, 'q': 0.875, 'trend': 200, 'freq': 'W'}, 'overlays': ['breakeven'], 'trade_symbols': ['QLD']}], 'risk_parity': True}
    overlays = []
