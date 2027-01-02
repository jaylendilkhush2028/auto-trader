"""Backlog idea #530285 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp25_ratio_regime_514492; sp25_lead_lag_514889; sp25_ibs_reversion_513095; ix469364_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 530285
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp25_ratio_regime_514492; sp25_lead_lag_514889; sp25_ibs_reversion_513095; ix469364_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EEM", "SPY", "IEF", "SHY", "SMH", "TLT", "SSO", "HYG", "QLD", "XLK", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD"]
    trade_symbols = ["SSO", "TLT", "QLD", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF', 'SHY', 'SMH', 'TLT', 'SSO'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 150, 'risk_on': ['SSO'], 'risk_off': ['TLT']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF', 'QLD', 'XLK', 'SSO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.49, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 13, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
