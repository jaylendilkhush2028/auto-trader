"""Backlog idea #161308 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_volume_reversal_69306; sp1_ibs_reversion_18807; g_band_tqqq_200_0p03.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 161308
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_volume_reversal_69306; sp1_ibs_reversion_18807; g_band_tqqq_200_0p03."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['QQQ', 'TQQQ'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'k': 1, 'vol_n': 100, 'hi': 1.5, 'lo': 0.7, 'move': 0.005, 'mode': 'filter', 'hold': 2, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.03}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
