"""Backlog idea #114197 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp8_correlation_regime_90486; sp9_vol_of_vol_regime_106641.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114197
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp8_correlation_regime_90486; sp9_vol_of_vol_regime_106641."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TLT", "TQQQ", "UPRO", "DIA", "IWM", "QLD", "SHY"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TLT', 'TQQQ', 'UPRO', 'DIA'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 176, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'vol_of_vol_regime', 'symbols': ['IWM', 'QLD', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'SHY', 'vol_n': 10, 'vv_n': 126, 'kind': 'dlog', 'lookback': 756, 'q': 0.7, 'mode': 'scale', 'target': 1.0, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
