"""Backlog idea #154004 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73920; sp4_lead_lag_44006; sp7_ibs_reversion_70696.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 154004
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73920; sp4_lead_lag_44006; sp7_ibs_reversion_70696."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "GLD", "HYG", "SHY", "SPY", "TLT", "TQQQ"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['QQQ', 'IEF', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'k': 1, 'vol_n': 200, 'hi': 2.0, 'lo': 0.7, 'move': 0.01, 'mode': 'filter', 'hold': 2, 'trend': 25, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.25, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
