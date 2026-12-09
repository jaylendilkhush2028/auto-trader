"""Backlog idea #88827 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix60587_amihud_regime; sp1_correlation_regime_28237; sp1_ibs_reversion_19832; sp1_lead_lag_22995.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 88827
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix60587_amihud_regime; sp1_correlation_regime_28237; sp1_ibs_reversion_19832; sp1_lead_lag_22995."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD", "HYG", "QQQ", "IEF", "SPY"]
    trade_symbols = ["UPRO", "TLT", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 202, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 30, 'lookback': 756, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.8}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
