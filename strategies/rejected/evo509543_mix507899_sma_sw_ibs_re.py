"""Backlog idea #509543 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp24_sma_switch_495401; ix481785_ibs_reversion | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 509543
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp24_sma_switch_495401; ix481785_ibs_reversion | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "GLD", "SMH", "SPY"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'SMH'], 'params': {'on': 'QQQ', 'n': 160, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
