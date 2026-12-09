"""Backlog idea #30138 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22805; sp1_correlation_regime_29689; g_season_qqq_tlt_no_sep.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30138
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22805; sp1_correlation_regime_29689; g_season_qqq_tlt_no_sep."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO"]
    trade_symbols = ["XLK", "TLT", "UPRO", "QQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TLT', 'XLK'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 15, 'lookback': 504, 'q': 0.9, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'seasonal_switch', 'symbols': ['QQQ', 'TLT'], 'params': {'risky': ['QQQ'], 'safe': ['TLT'], 'months': [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
