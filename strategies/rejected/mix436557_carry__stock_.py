"""Backlog idea #436557 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp23_carry_unwind_regime_432680; sp23_stock_bond_corr_regime_431811.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436557
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp23_carry_unwind_regime_432680; sp23_stock_bond_corr_regime_431811."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["FXF", "QLD", "XLU", "QQQ", "IEF", "TLT"]
    trade_symbols = ["QLD", "XLU", "QQQ", "IEF", "TLT"]
    params = {'parts': [{'family': 'carry_unwind_regime', 'symbols': ['FXF', 'QLD', 'XLU'], 'params': {'funding': 'FXF', 'target': 'none', 'n': 5, 'vol_n': 126, 'enter': 2.0, 'exit': 0.0, 'risk_on': 'QLD', 'risk_off': 'XLU', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLU']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 5, 'trend': 160}, 'overlays': ['market_trend'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
