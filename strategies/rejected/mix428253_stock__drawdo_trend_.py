"""Backlog idea #428253 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix369377_stock_bond_corr_regime; g_ddc_tqqq_15_20; ix367566_trend_and_vol.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428253
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix369377_stock_bond_corr_regime; g_ddc_tqqq_15_20; ix367566_trend_and_vol."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "IEF", "SMH", "TQQQ", "SPY", "GLD", "QLD"]
    trade_symbols = ["XLK", "TLT", "IEF", "SMH", "TQQQ", "SPY", "GLD", "QLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 6, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 400, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'atr_filter'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
