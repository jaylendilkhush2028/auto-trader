"""Backlog idea #159912 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp2_correlation_regime_34634; sp6_amihud_regime_68203.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 159912
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp2_correlation_regime_34634; sp6_amihud_regime_68203."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "IWM", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'IWM', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 25, 'lookback': 252, 'q': 0.99, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
