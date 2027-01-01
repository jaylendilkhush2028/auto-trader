"""Backlog idea #438187 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix378335_volume_reversal; g_lead_hyg_20_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438187
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix378335_volume_reversal; g_lead_hyg_20_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "SHY", "QLD", "HYG", "TQQQ"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['QQQ', 'IEF', 'SHY', 'QLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'QLD', 'risk_off': 'SHY', 'k': 1, 'vol_n': 100, 'hi': 2.0, 'lo': 0.56, 'move': 0.008, 'mode': 'filter', 'hold': 2, 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
