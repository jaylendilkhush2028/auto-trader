"""Backlog idea #159945 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp7_volume_reversal_73988; sp1_lead_lag_22497.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 159945
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp7_volume_reversal_73988; sp1_lead_lag_22497."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "QQQ", "SHY", "TQQQ", "GLD", "LQD", "TLT"]
    trade_symbols = ["TQQQ", "GLD", "SHY"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['DIA', 'QQQ', 'SHY', 'TQQQ', 'GLD'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'k': 10, 'vol_n': 200, 'hi': 2.0, 'lo': 0.7, 'move': 0.02, 'mode': 'filter', 'hold': 2, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
