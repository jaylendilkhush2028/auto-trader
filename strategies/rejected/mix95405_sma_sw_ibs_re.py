"""Backlog idea #95405 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp6_sma_switch_62359; sp1_ibs_reversion_20475.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95405
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp6_sma_switch_62359; sp1_ibs_reversion_20475."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "IEF", "GLD", "UPRO", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'GLD', 'UPRO', 'TQQQ'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
