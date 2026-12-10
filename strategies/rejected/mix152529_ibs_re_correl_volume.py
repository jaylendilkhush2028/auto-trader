"""Backlog idea #152529 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_ibs_reversion_70705; auto57239_correlation_regime; sp7_volume_reversal_73354.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152529
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_ibs_reversion_70705; auto57239_correlation_regime; sp7_volume_reversal_73354."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "SHY", "QLD"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'volume_reversal', 'symbols': ['SPY', 'IEF', 'TQQQ', 'QLD'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'IEF', 'k': 1, 'vol_n': 200, 'hi': 1.3, 'lo': 0.8, 'move': 0.01, 'mode': 'filter', 'hold': 1, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
