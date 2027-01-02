"""Backlog idea #504231 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp24_trend_and_vol_494296; sp23_correlation_regime_432218; ix481785_ibs_reversion; ix491563_amihud_regime | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 504231
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp24_trend_and_vol_494296; sp23_correlation_regime_432218; ix481785_ibs_reversion; ix491563_amihud_regime | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "IEF", "DIA", "SHY", "TQQQ", "TLT", "IWM", "UPRO"]
    trade_symbols = ["SPY", "QQQ", "GLD", "TQQQ", "TLT", "UPRO"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 12, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 176}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'IEF', 'DIA', 'SHY', 'GLD', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 17, 'lookback': 252, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 25, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 8}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
