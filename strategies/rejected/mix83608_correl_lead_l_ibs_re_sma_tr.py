"""Backlog idea #83608 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28177; sp1_lead_lag_24382; sp1_ibs_reversion_20514; sp6_sma_trend_62311.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83608
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28177; sp1_lead_lag_24382; sp1_ibs_reversion_20514; sp6_sma_trend_62311."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SHY", "HYG", "IEF", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "IEF", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 252, 'q': 0.7, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SMH', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.4, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_trend', 'symbols': ['SMH'], 'params': {'n': 189, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
