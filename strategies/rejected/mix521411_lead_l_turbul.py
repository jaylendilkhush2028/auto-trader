"""Backlog idea #521411 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_lead_hyg_63_qld_ief; sp24_turbulence_regime_498255.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521411
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_lead_hyg_63_qld_ief; sp24_turbulence_regime_498255."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QLD", "IEF", "SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "TQQQ"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'TQQQ'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'lookback': 504, 'smooth': 21, 'rank_n': 504, 'off_q': 0.8, 'on_q': 0.8, 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
