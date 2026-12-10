"""Backlog idea #114247 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp9_vol_of_vol_regime_106654; auto57552_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114247
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp9_vol_of_vol_regime_106654; auto57552_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "SSO", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ"]
    trade_symbols = ["SSO", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'vol_of_vol_regime', 'symbols': ['SPY', 'SSO', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'SSO', 'risk_off': 'GLD', 'vol_n': 10, 'vv_n': 21, 'kind': 'dlog', 'lookback': 504, 'q': 0.75, 'mode': 'rising', 'target': 1.0, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
