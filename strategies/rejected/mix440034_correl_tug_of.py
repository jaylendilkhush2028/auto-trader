"""Backlog idea #440034 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp23_correlation_regime_432099; ix380092_tug_of_war_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 440034
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp23_correlation_regime_432099; ix380092_tug_of_war_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "SHY", "UPRO", "DIA", "QQQ", "TLT", "TQQQ"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'SHY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 176, 'q': 0.9, 'trend': 144, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'tug_of_war_regime', 'symbols': ['DIA', 'QQQ', 'TLT', 'TQQQ'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 4, 'mode': 'divergence', 'ma': 200, 'thr': 0.02, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
