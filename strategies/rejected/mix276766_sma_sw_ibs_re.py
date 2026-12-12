"""Backlog idea #276766 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp15_sma_switch_175687; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 276766
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp15_sma_switch_175687; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "IEF", "GLD", "IWM", "TQQQ", "QLD"]
    trade_symbols = ["QLD", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'GLD', 'IWM', 'TQQQ', 'QLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
