"""Backlog idea #436438 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp23_stock_bond_corr_regime_431975; sp23_carry_unwind_regime_432680.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436438
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp23_stock_bond_corr_regime_431975; sp23_carry_unwind_regime_432680."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "GLD", "SMH", "TQQQ", "FXF", "QLD", "XLU"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "XLU"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'GLD', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 800}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'carry_unwind_regime', 'symbols': ['FXF', 'QLD', 'XLU'], 'params': {'funding': 'FXF', 'target': 'none', 'n': 5, 'vol_n': 126, 'enter': 2.0, 'exit': 0.0, 'risk_on': 'QLD', 'risk_off': 'XLU', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLU']}], 'risk_parity': True}
    overlays = []
