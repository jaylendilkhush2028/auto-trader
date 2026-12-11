"""Backlog idea #236302 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_tsmom_tqqq_63_0_m; g_lead_lqd_63_qld_ief; sp11_tug_of_war_regime_133555.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236302
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_tsmom_tqqq_63_0_m; g_lead_lqd_63_qld_ief; sp11_tug_of_war_regime_133555."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "QLD", "IEF", "QQQ", "SMH", "GLD"]
    trade_symbols = ["TQQQ", "QLD", "IEF", "SMH", "GLD"]
    params = {'parts': [{'family': 'tsmom', 'symbols': ['TQQQ'], 'params': {'n': 63, 'skip': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'tug_of_war_regime', 'symbols': ['QQQ', 'SMH', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 10, 'mode': 'divergence', 'ma': 200, 'thr': 0.02, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
