"""Backlog idea #184675 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix88253_correlation_regime; sp6_volume_reversal_69306.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 184675
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix88253_correlation_regime; sp6_volume_reversal_69306."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TQQQ", "QQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 13, 'lookback': 51, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'TQQQ'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'k': 1, 'vol_n': 100, 'hi': 1.5, 'lo': 0.7, 'move': 0.005, 'mode': 'filter', 'hold': 2, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': True}
    overlays = []
