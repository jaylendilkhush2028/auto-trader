"""Backlog idea #242074 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp10_ibs_reversion_115959; sp12_sma_switch_143579.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 242074
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp10_ibs_reversion_115959; sp12_sma_switch_143579."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "QQQ", "GLD"]
    trade_symbols = ["TQQQ", "QQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'n': 800, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
