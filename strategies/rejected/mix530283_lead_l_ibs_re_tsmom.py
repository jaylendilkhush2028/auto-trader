"""Backlog idea #530283 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp25_lead_lag_514580; sp25_ibs_reversion_514025; g_tsmom_tqqq_63_0_m.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 530283
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp25_lead_lag_514580; sp25_ibs_reversion_514025; g_tsmom_tqqq_63_0_m."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "SPY", "XLK", "SMH", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'SPY', 'XLK', 'SMH', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 106, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.8, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'tsmom', 'symbols': ['TQQQ'], 'params': {'n': 63, 'skip': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
