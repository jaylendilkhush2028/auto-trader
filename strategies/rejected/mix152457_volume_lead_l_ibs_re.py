"""Backlog idea #152457 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73424; sp7_lead_lag_72049; auto53521_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152457
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73424; sp7_lead_lag_72049; auto53521_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "GLD", "TLT", "HYG", "SHY", "SPY", "QLD", "IEF", "TQQQ"]
    trade_symbols = ["XLK", "TLT", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['QQQ', 'XLK', 'GLD', 'TLT'], 'params': {'gauge': 'QQQ', 'risk_on': 'XLK', 'risk_off': 'TLT', 'k': 10, 'vol_n': 100, 'hi': 1.2, 'lo': 0.8, 'move': 0.005, 'mode': 'filter', 'hold': 1, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'QLD', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
