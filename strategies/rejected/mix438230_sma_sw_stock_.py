"""Backlog idea #438230 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix379935_sma_switch; sp23_stock_bond_corr_regime_431943.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438230
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix379935_sma_switch; sp23_stock_bond_corr_regime_431943."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "GLD", "SPY", "TQQQ", "XLK", "TLT", "IEF"]
    trade_symbols = ["TQQQ", "GLD", "XLK", "TLT", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY', 'TQQQ'], 'params': {'on': 'QQQ', 'n': 192, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 6, 'trend': 225}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
