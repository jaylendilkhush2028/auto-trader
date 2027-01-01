"""Backlog idea #443609 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp23_correlation_regime_432165; g_tsmom_tqqq_189_0_m.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 443609
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp23_correlation_regime_432165; g_tsmom_tqqq_189_0_m."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 5, 'lookback': 126, 'q': 0.75, 'trend': 200, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'tsmom', 'symbols': ['TQQQ'], 'params': {'n': 189, 'skip': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
