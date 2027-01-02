"""Backlog idea #521531 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_sma_tqqq_200_d; sp24_turbulence_regime_498223; g_lead_lqd_20_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521531
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_sma_tqqq_200_d; sp24_turbulence_regime_498223; g_lead_lqd_20_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "IWM", "HYG", "LQD", "TLT", "SSO", "GLD", "IEF"]
    trade_symbols = ["TQQQ", "SSO", "GLD", "IEF"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'SSO', 'GLD'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 504, 'smooth': 10, 'rank_n': 756, 'off_q': 0.8, 'on_q': 0.6, 'risk_on': 'SSO', 'risk_off': 'GLD', 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
