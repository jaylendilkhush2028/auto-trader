"""Backlog idea #57027 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp2_correlation_regime_34432; sp1_lead_lag_24195; sp1_ibs_reversion_19608 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57027
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp2_correlation_regime_34432; sp1_lead_lag_24195; sp1_ibs_reversion_19608 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "SHY", "HYG", "QQQ", "GLD", "QLD"]
    trade_symbols = ["SPY", "SHY", "QLD", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SPY', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
