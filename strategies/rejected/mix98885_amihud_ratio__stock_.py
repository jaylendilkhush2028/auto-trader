"""Backlog idea #98885 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix60587_amihud_regime; g_ratio_xli_xlu_50_tqqq_ief; sp8_stock_bond_corr_regime_89073.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 98885
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix60587_amihud_regime; g_ratio_xli_xlu_50_tqqq_ief; sp8_stock_bond_corr_regime_89073."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "TLT", "XLI", "XLU", "TQQQ", "IEF", "XLK", "SPY", "SSO"]
    trade_symbols = ["UPRO", "TLT", "TQQQ", "IEF", "SSO"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 202, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SSO', 'IEF'], 'params': {'eq': 'SSO', 'bond': 'IEF', 'n': 10, 'trend': 560}, 'overlays': ['atr_filter'], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
