"""Backlog idea #184617 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp15_inflation_surge_regime_179674; sp1_ibs_reversion_18936; g_lead_hyg_20_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 184617
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp15_inflation_surge_regime_179674; sp1_ibs_reversion_18936; g_lead_hyg_20_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TIP", "IEF", "DBC", "QLD", "TQQQ", "HYG", "SHY"]
    trade_symbols = ["QLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'DBC', 'QLD'], 'params': {'gauge': 'both', 'growth': 'QLD', 'hedge': 'cash', 'n': 189, 'signal': 'pct', 'thr': 0.4, 'lookback': 756, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
