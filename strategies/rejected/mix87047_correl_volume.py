"""Backlog idea #87047 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto53389_correlation_regime; sp6_volume_reversal_69739.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87047
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto53389_correlation_regime; sp6_volume_reversal_69739."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT", "GLD", "QQQ", "QLD"]
    trade_symbols = ["TQQQ", "GLD", "QLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'QLD', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'QLD', 'risk_off': 'GLD', 'k': 5, 'vol_n': 100, 'hi': 1.5, 'lo': 0.7, 'move': 0.01, 'mode': 'filter', 'hold': 1, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
