"""Backlog idea #507760 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp24_trend_and_vol_494927; sp24_turbulence_regime_498061; ix432922_correlation_regime; ix481785_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507760
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp24_trend_and_vol_494927; sp24_turbulence_regime_498061; ix432922_correlation_regime; ix481785_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "GLD", "SPY", "IEF", "TLT", "SMH", "XLP", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "TQQQ"]
    trade_symbols = ["QQQ", "GLD", "SMH", "XLP", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD', 'SPY', 'IEF'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'TLT', 'GLD', 'SMH', 'XLP'], 'params': {'members': ['SPY', 'TLT', 'GLD'], 'lookback': 252, 'smooth': 21, 'rank_n': 504, 'off_q': 0.75, 'on_q': 0.55, 'risk_on': 'SMH', 'risk_off': 'XLP', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['SMH', 'XLP']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 6, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['market_trend']
