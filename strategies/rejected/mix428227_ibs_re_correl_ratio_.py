"""Backlog idea #428227 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix369405_ibs_reversion; evo326892_sp14_correlation_regime_167538; ix367698_ratio_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428227
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix369405_ibs_reversion; evo326892_sp14_correlation_regime_167538; ix367698_ratio_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "SPY", "SMH", "IWM", "QQQ", "GLD"]
    trade_symbols = ["UPRO", "TQQQ", "IEF", "SMH", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.3, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': ['scale_out', 'atr_filter'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD', 'SMH'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 250, 'risk_on': ['SMH'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': False}
    overlays = []
