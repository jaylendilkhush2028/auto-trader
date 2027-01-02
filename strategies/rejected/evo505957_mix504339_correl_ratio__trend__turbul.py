"""Backlog idea #505957 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto486252_correlation_regime; g_ratio_smh_spy_200_qld_ief; sp24_trend_and_vol_494880; sp24_turbulence_regime_497844 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 505957
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto486252_correlation_regime; g_ratio_smh_spy_200_qld_ief; sp24_trend_and_vol_494880; sp24_turbulence_regime_497844 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "SPY", "SHY", "SMH", "QLD", "GLD", "TLT"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "IEF", "SPY", "GLD", "XLP"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SPY', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD'], 'params': {'on': 'SPY', 'trend': 250, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 189}, 'overlays': [], 'trade_symbols': None}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'TLT', 'GLD', 'XLP'], 'params': {'members': ['SPY', 'TLT', 'GLD'], 'lookback': 252, 'smooth': 10, 'rank_n': 252, 'off_q': 0.75, 'on_q': 0.55, 'risk_on': 'SPY', 'risk_off': 'XLP', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'XLP']}], 'risk_parity': False}
    overlays = ['crash_vol']
