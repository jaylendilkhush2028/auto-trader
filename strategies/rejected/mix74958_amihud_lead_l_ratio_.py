"""Backlog idea #74958 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_amihud_regime_66562; sp1_lead_lag_24382; auto57779_ratio_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74958
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_amihud_regime_66562; sp1_lead_lag_24382; auto57779_ratio_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "TLT", "HYG", "XLK", "IEF", "TQQQ", "EEM", "SPY", "UPRO"]
    trade_symbols = ["SMH", "TLT", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'TLT', 'n': 42, 'lookback': 252, 'q': 0.48, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SMH', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'UPRO', 'IEF', 'TQQQ'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 140, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
