"""Backlog idea #519750 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp24_turbulence_regime_498271; g_lead_hyg_63_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519750
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp24_turbulence_regime_498271; g_lead_hyg_63_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "HYG", "LQD", "TLT", "TQQQ", "XLP", "IEF"]
    trade_symbols = ["TQQQ", "XLP", "IEF"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'TQQQ', 'XLP'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 756, 'smooth': 10, 'rank_n': 504, 'off_q': 0.75, 'on_q': 0.45, 'risk_on': 'TQQQ', 'risk_off': 'XLP', 'trend': 0, 'freq': 'W'}, 'overlays': ['vol_target'], 'trade_symbols': ['TQQQ', 'XLP']}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
