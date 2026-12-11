"""Backlog idea #135406 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp6_volume_reversal_68878; sp2_correlation_regime_34294; sp1_ibs_reversion_20475 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135406
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp6_volume_reversal_68878; sp2_correlation_regime_34294; sp1_ibs_reversion_20475 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "TQQQ"]
    trade_symbols = ["QQQ", "TLT", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['SPY', 'QQQ', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'TLT', 'k': 5, 'vol_n': 20, 'hi': 1.2, 'lo': 0.7, 'move': 0.02, 'mode': 'filter', 'hold': 3, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 100, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
