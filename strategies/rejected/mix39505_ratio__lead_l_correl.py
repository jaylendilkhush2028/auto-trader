"""Backlog idea #39505 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xly_xlp_200_qld_ief; sp1_lead_lag_23938; sp1_correlation_regime_29474.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39505
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xly_xlp_200_qld_ief; sp1_lead_lag_23938; sp1_correlation_regime_29474."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "XLP", "QLD", "IEF", "HYG", "QQQ", "TLT", "SPY", "SHY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLI", "XLU", "XLB", "SMH"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "TLT", "SMH"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'QLD', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 60, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'TLT', 'n': 15, 'lookback': 126, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': True}
    overlays = []
