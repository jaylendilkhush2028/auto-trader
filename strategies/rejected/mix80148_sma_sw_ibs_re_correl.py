"""Backlog idea #80148 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_sma_switch_61999; ix50738_ibs_reversion; auto57311_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80148
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_sma_switch_61999; ix50738_ibs_reversion; auto57311_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SHY"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'n': 84, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.84, 'max_hold': 9, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'GLD', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 8, 'lookback': 252, 'q': 0.8, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
