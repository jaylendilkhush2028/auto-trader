"""Backlog idea #108924 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp5_correlation_regime_50049; sp7_semivariance_regime_74258; sp8_stock_bond_corr_regime_90053.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 108924
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp5_correlation_regime_50049; sp7_semivariance_regime_74258; sp8_stock_bond_corr_regime_90053."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "TQQQ", "IWM", "SHY", "TLT", "SMH", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "SMH", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'semivariance_regime', 'symbols': ['IWM', 'TQQQ', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 42, 'lookback': 756, 'q': 0.75, 'mode': 'switch', 'target': 0.15, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH', 'IEF'], 'params': {'eq': 'SMH', 'bond': 'IEF', 'n': 11, 'trend': 128}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': False}
    overlays = []
