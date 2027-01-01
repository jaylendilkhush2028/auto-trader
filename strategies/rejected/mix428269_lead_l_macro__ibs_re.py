"""Backlog idea #428269 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_hyg_63_qld_ief; ix369447_macro_momentum_regime; evo232993_sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428269
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_hyg_63_qld_ief; ix369447_macro_momentum_regime; evo232993_sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QLD", "IEF", "XLI", "XLY", "XLU", "XLP", "DBC", "GLD", "TQQQ"]
    trade_symbols = ["QLD", "IEF", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'macro_momentum_regime', 'symbols': ['XLI', 'XLY', 'XLU', 'XLP', 'DBC', 'IEF', 'HYG', 'QLD', 'GLD'], 'params': {'gauges': ['growth', 'commodities', 'rates', 'credit'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 42, 'thr': -0.5, 'mode': 'scale', 'trend': 100, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.216, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
