"""Backlog idea #108986 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto57385_correlation_regime; sp6_amihud_regime_67741; sp7_semivariance_regime_74404.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 108986
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto57385_correlation_regime; sp6_amihud_regime_67741; sp7_semivariance_regime_74404."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "IEF", "GLD", "IWM", "SPY", "TQQQ", "TLT"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'IEF', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 12, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 50, 'freq': 'D', 'fast': 4}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'semivariance_regime', 'symbols': ['IWM', 'TQQQ', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 756, 'q': 0.8, 'mode': 'switch', 'target': 0.1, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
