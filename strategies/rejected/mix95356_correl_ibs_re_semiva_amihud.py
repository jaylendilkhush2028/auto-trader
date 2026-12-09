"""Backlog idea #95356 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto57741_correlation_regime; auto57261_ibs_reversion; sp7_semivariance_regime_74300; ix60587_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95356
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto57741_correlation_regime; auto57261_ibs_reversion; sp7_semivariance_regime_74300; ix60587_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TQQQ", "QQQ", "UPRO", "GLD", "IWM", "TLT"]
    trade_symbols = ["TQQQ", "SHY", "UPRO", "GLD", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 403, 'q': 0.792, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.188, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['QQQ', 'UPRO', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 21, 'lookback': 126, 'q': 0.6, 'mode': 'scale', 'target': 0.1, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 202, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}], 'risk_parity': False}
    overlays = []
