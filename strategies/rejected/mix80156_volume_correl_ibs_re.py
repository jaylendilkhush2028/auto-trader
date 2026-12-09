"""Backlog idea #80156 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_volume_reversal_69422; sp1_correlation_regime_29714; sp1_ibs_reversion_21133.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80156
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_volume_reversal_69422; sp1_correlation_regime_29714; sp1_ibs_reversion_21133."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "QLD", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['QQQ', 'QLD', 'SHY'], 'params': {'gauge': 'QQQ', 'risk_on': 'QLD', 'risk_off': 'SHY', 'k': 5, 'vol_n': 50, 'hi': 1.3, 'lo': 0.9, 'move': 0.02, 'mode': 'filter', 'hold': 3, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 756, 'q': 0.85, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
