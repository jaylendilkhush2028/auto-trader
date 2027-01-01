"""Backlog idea #434759 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix371104_amihud_regime; ix374640_stock_bond_corr_regime; ix378212_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434759
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix371104_amihud_regime; ix374640_stock_bond_corr_regime; ix378212_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ", "QQQ", "TLT", "SPY", "SSO", "XLK"]
    trade_symbols = ["TQQQ", "GLD", "TLT"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 76, 'q': 0.6, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'SMH', 'XLK', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 125}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
