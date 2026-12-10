"""Backlog idea #152521 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp8_correlation_regime_90486; sp1_ibs_reversion_18967; sp7_volume_reversal_73592.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152521
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp8_correlation_regime_90486; sp1_ibs_reversion_18967; sp7_volume_reversal_73592."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TLT", "TQQQ", "UPRO", "DIA", "QQQ"]
    trade_symbols = ["TQQQ", "TLT", "QQQ", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TLT', 'TQQQ', 'UPRO', 'DIA'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 176, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'k': 3, 'vol_n': 200, 'hi': 0.96, 'lo': 0.8, 'move': 0.0, 'mode': 'filter', 'hold': 5, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
