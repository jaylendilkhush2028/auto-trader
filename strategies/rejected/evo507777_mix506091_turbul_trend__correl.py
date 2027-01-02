"""Backlog idea #507777 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp24_turbulence_regime_498123; sp24_trend_and_vol_494943; evo493729_auto486348_correlation_regime | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507777
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp24_turbulence_regime_498123; sp24_trend_and_vol_494943; evo493729_auto486348_correlation_regime | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "EFA", "EEM", "XLK", "XLU", "QQQ", "GLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLB", "IEF", "TQQQ"]
    trade_symbols = ["XLK", "XLU", "SPY", "QQQ", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'XLK', 'XLU'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 126, 'smooth': 1, 'rank_n': 252, 'off_q': 0.75, 'on_q': 0.65, 'risk_on': 'XLK', 'risk_off': 'XLU', 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLU']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 300, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
