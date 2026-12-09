"""Backlog idea #47857 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xli_xlu_50_sso_ief; sp1_lead_lag_24489; sp1_correlation_regime_28841.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47857
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xli_xlu_50_sso_ief; sp1_lead_lag_24489; sp1_correlation_regime_28841."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "SSO", "IEF", "HYG", "XLK", "SPY", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "SMH", "GLD"]
    trade_symbols = ["SSO", "IEF", "QLD", "SMH", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SSO', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': False}
    overlays = []
