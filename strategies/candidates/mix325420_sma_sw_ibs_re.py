"""Backlog idea #325420 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp18_sma_switch_213894; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325420
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp18_sma_switch_213894; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SHY", "SPY", "TQQQ"]
    trade_symbols = ["QQQ", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SHY', 'SPY'], 'params': {'on': 'QQQ', 'n': 300, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
