"""Backlog idea #428276 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_band_tqqq_200_0p03; ix367647_ibs_reversion; ix369429_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428276
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_band_tqqq_200_0p03; ix367647_ibs_reversion; ix369429_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "LQD", "SHY", "SPY", "QQQ"]
    trade_symbols = ["TQQQ", "XLK", "QQQ", "SHY"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.03}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.225, 'exit': 0.448, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY', 'QQQ'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
