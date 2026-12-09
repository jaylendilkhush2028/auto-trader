"""Backlog idea #47856 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_24302; sp1_correlation_regime_27946.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47856
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_24302; sp1_correlation_regime_27946."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SHY"]
    trade_symbols = ["QLD", "IEF", "SSO", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'QLD'], 'params': {'leader': 'HYG', 'n': 56, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': False}
    overlays = []
