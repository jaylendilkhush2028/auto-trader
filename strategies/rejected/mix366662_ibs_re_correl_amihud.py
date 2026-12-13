"""Backlog idea #366662 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp19_ibs_reversion_221085; sp17_correlation_regime_202219; evo284560_sp15_amihud_regime_178126.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 366662
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp19_ibs_reversion_221085; sp17_correlation_regime_202219; evo284560_sp15_amihud_regime_178126."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "SHY", "GLD", "IWM", "UPRO", "QQQ", "IEF"]
    trade_symbols = ["TQQQ", "GLD", "QQQ", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 106, 'q': 0.75, 'trend': 125, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ', 'IEF', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 32, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
