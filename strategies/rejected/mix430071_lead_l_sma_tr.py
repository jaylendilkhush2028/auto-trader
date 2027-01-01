"""Backlog idea #430071 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix372900_lead_lag; g_sma_tqqq_50_d.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430071
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix372900_lead_lag; g_sma_tqqq_50_d."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "IEF", "SHY", "DIA", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'SHY', 'DIA', 'TQQQ', 'TLT'], 'params': {'leader': 'LQD', 'n': 202, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
