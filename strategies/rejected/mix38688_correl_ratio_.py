"""Backlog idea #38688 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_correlation_regime_29028; auto14284_ratio_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38688
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_correlation_regime_29028; auto14284_ratio_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "IWM", "SPY", "IEF", "TLT", "UPRO"]
    trade_symbols = ["SSO", "UPRO", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'cash', 'n': 42, 'lookback': 126, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO']}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'IEF', 'TLT', 'UPRO'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 112, 'risk_on': ['UPRO'], 'risk_off': ['TLT']}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'TLT']}], 'risk_parity': True}
    overlays = []
