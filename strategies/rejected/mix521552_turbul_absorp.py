"""Backlog idea #521552 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp24_turbulence_regime_498351; sp25_absorption_regime_517231.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521552
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp24_turbulence_regime_498351; sp25_absorption_regime_517231."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "TQQQ"]
    trade_symbols = ["QLD", "TQQQ", "XLU"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'lookback': 504, 'smooth': 42, 'rank_n': 756, 'off_q': 0.7, 'on_q': 0.6, 'risk_on': 'QLD', 'risk_off': 'cash', 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD']}, {'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'TQQQ', 'XLU'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 63, 'top': 1, 'fast': 21, 'slow': 126, 'enter': 0.75, 'exit': -0.5, 'risk_on': 'TQQQ', 'risk_off': 'XLU', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'XLU']}], 'risk_parity': True}
    overlays = []
