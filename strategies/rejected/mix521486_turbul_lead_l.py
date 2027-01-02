"""Backlog idea #521486 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp24_turbulence_regime_498368; g_lead_lqd_63_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521486
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp24_turbulence_regime_498368; g_lead_lqd_63_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TLT", "GLD", "XLK", "SHY", "LQD", "TQQQ"]
    trade_symbols = ["XLK", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'TLT', 'GLD', 'XLK', 'SHY'], 'params': {'members': ['SPY', 'TLT', 'GLD'], 'lookback': 756, 'smooth': 21, 'rank_n': 252, 'off_q': 0.7, 'on_q': 0.4, 'risk_on': 'XLK', 'risk_off': 'SHY', 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
