"""Backlog idea #53225 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp4_ibs_reversion_43581; sp2_correlation_regime_35873; sp5_stock_bond_corr_regime_49625; sp1_lead_lag_24195.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53225
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp4_ibs_reversion_43581; sp2_correlation_regime_35873; sp5_stock_bond_corr_regime_49625; sp1_lead_lag_24195."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "SHY", "QQQ", "TLT", "HYG", "GLD", "QLD"]
    trade_symbols = ["TQQQ", "SPY", "IEF", "QQQ", "TLT", "XLK", "QLD", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'IEF', 'n': 10, 'lookback': 176, 'q': 0.9, 'trend': 240, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 94}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
