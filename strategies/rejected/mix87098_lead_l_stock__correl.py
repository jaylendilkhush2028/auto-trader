"""Backlog idea #87098 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp4_lead_lag_43963; sp2_stock_bond_corr_regime_33682; ix86551_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87098
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp4_lead_lag_43963; sp2_stock_bond_corr_regime_33682; ix86551_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "TLT", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD"]
    trade_symbols = ["TQQQ", "TLT", "QQQ", "XLK", "QLD", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 8, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 21, 'lookback': 126, 'q': 0.6, 'trend': 200, 'freq': 'D'}, 'overlays': ['atr_filter'], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
