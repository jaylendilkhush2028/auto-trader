"""Backlog idea #150879 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_72851; sp7_ibs_reversion_70705; auto53602_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 150879
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_72851; sp7_ibs_reversion_70705; auto53602_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "XLK", "TLT", "SPY", "QLD", "TQQQ", "HYG", "IEF", "SHY", "GLD"]
    trade_symbols = ["QLD", "TLT", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['IWM', 'XLK', 'TLT', 'SPY', 'QLD'], 'params': {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'TLT', 'k': 5, 'vol_n': 100, 'hi': 1.2, 'lo': 0.63, 'move': 0.0, 'mode': 'filter', 'hold': 2, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF', 'SHY', 'GLD'], 'params': {'leader': 'HYG', 'n': 14, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
