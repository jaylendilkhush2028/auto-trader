"""Backlog idea #352304 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp20_stock_bond_corr_regime_237959; auto57239_correlation_regime; sp12_amihud_regime_146796.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 352304
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp20_stock_bond_corr_regime_237959; auto57239_correlation_regime; sp12_amihud_regime_146796."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "XLK", "IEF", "SMH", "SHY", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "IWM", "UPRO"]
    trade_symbols = ["QQQ", "TLT", "XLK", "IEF", "SMH", "SHY", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK', 'IEF', 'SMH', 'SHY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'SHY', 'n': 5, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 250, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
