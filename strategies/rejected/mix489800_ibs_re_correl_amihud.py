"""Backlog idea #489800 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix481785_ibs_reversion; evo464601_evo461062_ix429360_correlation_regime; ix489300_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 489800
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix481785_ibs_reversion; evo464601_evo461062_ix429360_correlation_regime; ix489300_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY", "DIA", "GLD", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'QQQ', 'GLD', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 151, 'q': 0.9, 'mode': 'rebound', 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
