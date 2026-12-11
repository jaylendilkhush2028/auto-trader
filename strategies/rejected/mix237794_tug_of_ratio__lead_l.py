"""Backlog idea #237794 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp11_tug_of_war_regime_133584; g_ratio_xhb_spy_200_tqqq_ief; g_lead_lqd_63_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 237794
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp11_tug_of_war_regime_133584; g_ratio_xhb_spy_200_tqqq_ief; g_lead_lqd_63_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "GLD", "XHB", "SPY", "TQQQ", "IEF", "LQD"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['QQQ', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 21, 'mode': 'divergence', 'ma': 20, 'thr': 0.0, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
