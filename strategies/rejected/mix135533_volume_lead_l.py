"""Backlog idea #135533 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp6_volume_reversal_69355; sp1_lead_lag_24053.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135533
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp6_volume_reversal_69355; sp1_lead_lag_24053."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "TQQQ", "SHY", "LQD", "QQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['DIA', 'TQQQ', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'k': 10, 'vol_n': 50, 'hi': 2.0, 'lo': 0.7, 'move': 0.005, 'mode': 'filter', 'hold': 1, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'DIA', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
