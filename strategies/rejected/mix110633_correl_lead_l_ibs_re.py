"""Backlog idea #110633 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp8_correlation_regime_90506; sp1_lead_lag_24277; sp4_ibs_reversion_43661.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 110633
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp8_correlation_regime_90506; sp1_lead_lag_24277; sp4_ibs_reversion_43661."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "HYG", "IEF", "TQQQ"]
    trade_symbols = ["XLK", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'cash', 'n': 45, 'lookback': 151, 'q': 0.99, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
