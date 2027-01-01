"""Backlog idea #438273 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp23_stock_bond_corr_regime_431717; sp23_carry_unwind_regime_432680.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438273
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp23_stock_bond_corr_regime_431717; sp23_carry_unwind_regime_432680."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "QLD", "FXF", "XLU"]
    trade_symbols = ["XLK", "TLT", "QLD", "XLU"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'carry_unwind_regime', 'symbols': ['FXF', 'QLD', 'XLU'], 'params': {'funding': 'FXF', 'target': 'none', 'n': 5, 'vol_n': 126, 'enter': 2.0, 'exit': 0.0, 'risk_on': 'QLD', 'risk_off': 'XLU', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLU']}], 'risk_parity': True}
    overlays = []
