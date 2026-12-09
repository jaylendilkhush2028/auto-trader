"""Backlog idea #88886 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto57261_ibs_reversion; auto57523_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 88886
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto57261_ibs_reversion; auto57523_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "QLD", "GLD", "TLT", "IEF"]
    trade_symbols = ["TQQQ", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.188, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'QLD', 'GLD', 'TLT', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 26, 'lookback': 126, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 2}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
