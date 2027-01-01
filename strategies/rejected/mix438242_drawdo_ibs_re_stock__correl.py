"""Backlog idea #438242 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_ddc_tqqq_15_20; ix378212_ibs_reversion; sp23_stock_bond_corr_regime_431975; ix376435_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438242
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_ddc_tqqq_15_20; ix378212_ibs_reversion; sp23_stock_bond_corr_regime_431975; ix376435_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "TLT", "SPY", "SSO", "GLD", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD"]
    trade_symbols = ["TQQQ", "TLT", "QLD"]
    params = {'parts': [{'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'GLD', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 800}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 15, 'lookback': 403, 'q': 0.7, 'trend': 150, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD']}], 'risk_parity': True}
    overlays = []
