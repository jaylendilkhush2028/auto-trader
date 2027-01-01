"""Backlog idea #430028 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_band_tqqq_200_0p01; g_ddc_tqqq_15_20; ix372991_correlation_regime; ix372907_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430028
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_band_tqqq_200_0p01; g_ddc_tqqq_15_20; ix372991_correlation_regime; ix372907_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TLT", "IEF"]
    trade_symbols = ["TQQQ", "XLY", "SHY", "XLK", "TLT", "SPY", "IEF"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.01}, 'overlays': [], 'trade_symbols': None}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLY', 'risk_off': 'SHY', 'n': 15, 'lookback': 1210, 'q': 0.75, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLY', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'TQQQ', 'IEF'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 4, 'trend': 180}, 'overlays': ['breakeven'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
