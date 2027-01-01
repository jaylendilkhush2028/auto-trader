"""Backlog idea #428317 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: evo326892_sp14_correlation_regime_167538; ix367703_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428317
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: evo326892_sp14_correlation_regime_167538; ix367703_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SPY", "SMH", "QQQ", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['QQQ', 'UPRO', 'SHY', 'SPY'], 'params': {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 8, 'lookback': 252, 'q': 0.475, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 2}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
