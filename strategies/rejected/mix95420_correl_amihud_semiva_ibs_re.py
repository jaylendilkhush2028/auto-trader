"""Backlog idea #95420 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp2_correlation_regime_35522; sp6_amihud_regime_66612; sp7_semivariance_regime_74311; auto57725_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95420
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp2_correlation_regime_35522; sp6_amihud_regime_66612; sp7_semivariance_regime_74311; auto57725_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO", "IWM", "SMH", "GLD", "DIA", "QQQ", "QLD"]
    trade_symbols = ["UPRO", "IEF", "GLD", "QQQ", "QLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 34, 'lookback': 378, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'semivariance_regime', 'symbols': ['DIA', 'QQQ', 'IEF'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'IEF', 'n': 42, 'lookback': 504, 'q': 0.85, 'mode': 'good_out', 'target': 0.12, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
