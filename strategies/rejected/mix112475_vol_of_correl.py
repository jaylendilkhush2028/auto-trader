"""Backlog idea #112475 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp9_vol_of_vol_regime_106438; sp2_correlation_regime_34423.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 112475
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp9_vol_of_vol_regime_106438; sp2_correlation_regime_34423."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SSO", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO", "GLD", "TQQQ"]
    trade_symbols = ["SSO", "SHY", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'vol_of_vol_regime', 'symbols': ['IWM', 'SSO', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'SSO', 'risk_off': 'SHY', 'vol_n': 10, 'vv_n': 63, 'kind': 'dlog', 'lookback': 1260, 'q': 0.6, 'mode': 'rising', 'target': 1.25, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
