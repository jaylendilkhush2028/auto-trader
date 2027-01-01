"""Backlog idea #436467 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix374807_policy_stance_regime; g_lead_lqd_63_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436467
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix374807_policy_stance_regime; g_lead_lqd_63_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SHY", "BIL", "QLD", "XLU", "LQD", "TQQQ", "IEF"]
    trade_symbols = ["QLD", "XLU", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'QLD', 'XLU'], 'params': {'gauge': 'front', 'risk_on': 'QLD', 'risk_off': 'XLU', 'n': 21, 'signal': 'pct', 'thr': 0.1, 'lookback': 252, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['QLD', 'XLU']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
