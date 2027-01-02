"""Backlog idea #519713 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp24_turbulence_regime_498318; g_ddc_tqqq_15_20.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519713
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp24_turbulence_regime_498318; g_ddc_tqqq_15_20."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "HYG", "LQD", "TLT", "XLK", "GLD", "TQQQ"]
    trade_symbols = ["XLK", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'XLK', 'GLD'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 756, 'smooth': 1, 'rank_n': 252, 'off_q': 0.75, 'on_q': 0.45, 'risk_on': 'XLK', 'risk_off': 'GLD', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
