"""Backlog idea #150913 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73220; sp7_ibs_reversion_70884; ix77728_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 150913
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73220; sp7_ibs_reversion_70884; ix77728_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IEF", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QQQ", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['SPY', 'QQQ', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'IEF', 'k': 5, 'vol_n': 25, 'hi': 1.75, 'lo': 0.56, 'move': 0.01, 'mode': 'filter', 'hold': 5, 'trend': 200, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 4, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
