"""Backlog idea #523265 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp25_absorption_regime_517480; sp24_turbulence_regime_498253; g_lead_lqd_63_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523265
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp25_absorption_regime_517480; sp24_turbulence_regime_498253; g_lead_lqd_63_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "SMH", "XLP", "IWM", "UPRO", "LQD", "TQQQ", "IEF"]
    trade_symbols = ["SMH", "XLP", "UPRO", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'SMH', 'XLP'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 126, 'top': 1, 'fast': 5, 'slow': 252, 'enter': 0.5, 'exit': -1.0, 'risk_on': 'SMH', 'risk_off': 'XLP', 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['SMH', 'XLP']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'UPRO', 'XLP'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 126, 'smooth': 10, 'rank_n': 252, 'off_q': 0.8, 'on_q': 0.5, 'risk_on': 'UPRO', 'risk_off': 'XLP', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['UPRO', 'XLP']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
