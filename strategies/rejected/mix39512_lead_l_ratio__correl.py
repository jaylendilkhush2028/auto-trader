"""Backlog idea #39512 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22633; g_ratio_xly_xlp_200_upro_shy; sp1_correlation_regime_29564.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39512
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22633; g_ratio_xly_xlp_200_upro_shy; sp1_correlation_regime_29564."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "XLK", "XLY", "XLP", "UPRO", "XLF", "XLE", "XLV", "XLI", "XLU", "XLB", "QLD", "GLD"]
    trade_symbols = ["XLK", "SHY", "UPRO", "QLD", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'XLK'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'UPRO', 'SHY'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
