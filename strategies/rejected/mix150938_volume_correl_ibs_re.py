"""Backlog idea #150938 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73067; auto53389_correlation_regime; sp1_ibs_reversion_19404.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 150938
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73067; auto53389_correlation_regime; sp1_ibs_reversion_19404."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "QQQ", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT", "GLD"]
    trade_symbols = ["QQQ", "IEF", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['IWM', 'QQQ', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'IEF', 'k': 1, 'vol_n': 50, 'hi': 2.0, 'lo': 0.8, 'move': 0.0, 'mode': 'filter', 'hold': 1, 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
