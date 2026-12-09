"""Backlog idea #87086 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix86610_stock_bond_corr_regime; sp1_ibs_reversion_20296; sp6_amihud_regime_66942.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87086
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix86610_stock_bond_corr_regime; sp1_ibs_reversion_20296; sp6_amihud_regime_66942."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SHY", "UPRO", "SPY", "TQQQ"]
    trade_symbols = ["XLK", "TLT", "SHY", "UPRO", "TQQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SHY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 113}, 'overlays': ['breakeven'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'exit': 0.8, 'entry': 0.16}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 44, 'lookback': 252, 'q': 0.3, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
