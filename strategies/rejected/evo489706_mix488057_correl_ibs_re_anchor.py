"""Backlog idea #489706 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix429360_correlation_regime; sp10_ibs_reversion_115959; ix487586_anchor_52w | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 489706
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix429360_correlation_regime; sp10_ibs_reversion_115959; ix487586_anchor_52w | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "IWM", "SMH", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'anchor_52w', 'symbols': ['IWM', 'SMH'], 'params': {'anchor': 'IWM', 'risk_on': 'SMH', 'risk_off': 'cash', 'window': 126, 'hist': 1260, 'beta': 0.5, 'mode': 'level', 'freq': 'W', 'thr': 0.96, 'lookback': 630}, 'overlays': [], 'trade_symbols': ['SMH']}], 'risk_parity': True}
    overlays = ['crash_vol']
