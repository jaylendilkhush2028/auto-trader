"""Backlog idea #523271 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_cross_tqqq_50_150; g_lead_lqd_20_tqqq_ief; sp24_turbulence_regime_498238.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523271
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_cross_tqqq_50_150; g_lead_lqd_20_tqqq_ief; sp24_turbulence_regime_498238."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "IEF", "SPY", "IWM", "HYG", "TLT", "SMH", "XLU"]
    trade_symbols = ["TQQQ", "IEF", "SMH", "XLU"]
    params = {'parts': [{'family': 'sma_cross', 'symbols': ['TQQQ'], 'params': {'fast': 50, 'slow': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'SMH', 'XLU'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 126, 'smooth': 1, 'rank_n': 756, 'off_q': 0.8, 'on_q': 0.6, 'risk_on': 'SMH', 'risk_off': 'XLU', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'XLU']}], 'risk_parity': False}
    overlays = []
