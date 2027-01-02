"""Backlog idea #521463 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp24_turbulence_regime_498260; g_lead_hyg_63_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521463
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp24_turbulence_regime_498260; g_lead_hyg_63_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "HYG", "LQD", "TLT", "UPRO", "XLU", "TQQQ", "IEF"]
    trade_symbols = ["UPRO", "XLU", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'UPRO', 'XLU'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 126, 'smooth': 21, 'rank_n': 756, 'off_q': 0.75, 'on_q': 0.55, 'risk_on': 'UPRO', 'risk_off': 'XLU', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'XLU']}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
