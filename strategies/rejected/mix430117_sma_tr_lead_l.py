"""Backlog idea #430117 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_sma_tqqq_200_d; ix371121_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430117
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_sma_tqqq_200_d; ix371121_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "QQQ", "TLT", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['atr_filter'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
