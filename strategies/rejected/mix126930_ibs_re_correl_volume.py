"""Backlog idea #126930 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20056; sp2_correlation_regime_35426; sp6_volume_reversal_68641.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 126930
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20056; sp2_correlation_regime_35426; sp6_volume_reversal_68641."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "SSO", "SPY", "UPRO", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "UPRO", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'SSO', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'volume_reversal', 'symbols': ['SPY', 'UPRO', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'UPRO', 'risk_off': 'IEF', 'k': 5, 'vol_n': 100, 'hi': 1.75, 'lo': 0.9, 'move': 0.0, 'mode': 'filter', 'hold': 3, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': True}
    overlays = []
