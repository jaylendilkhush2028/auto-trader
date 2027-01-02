"""Backlog idea #509517 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp24_sma_switch_495702; sp10_ibs_reversion_115959 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 509517
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp24_sma_switch_495702; sp10_ibs_reversion_115959 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "QLD", "GLD", "SPY", "TQQQ"]
    trade_symbols = ["QLD", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'n': 160, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'crash_vol'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['market_trend']
