"""Backlog idea #507774 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp24_sma_switch_495107; sp24_trend_and_vol_494962; evo493729_auto486348_correlation_regime | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507774
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp24_sma_switch_495107; sp24_trend_and_vol_494962; evo493729_auto486348_correlation_regime | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SHY", "SSO", "SMH", "SPY", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "TQQQ"]
    trade_symbols = ["SMH", "SHY", "SPY", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'SHY', 'SSO', 'SMH'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['SMH'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD'], 'params': {'on': 'SPY', 'trend': 200, 'n': 28, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 189}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
