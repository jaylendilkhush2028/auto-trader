"""Backlog idea #428306 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix367723_amihud_regime; g_lead_lqd_63_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428306
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix367723_amihud_regime; g_lead_lqd_63_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "QQQ", "SHY", "IEF", "LQD", "QLD"]
    trade_symbols = ["QQQ", "SHY", "QLD", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['DIA', 'QQQ', 'SHY', 'IEF'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 504, 'q': 0.99, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 1}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
