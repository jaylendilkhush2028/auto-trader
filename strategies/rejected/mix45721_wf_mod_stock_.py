"""Backlog idea #45721 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_wf_model_24688; sp2_stock_bond_corr_regime_33029.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45721
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_wf_model_24688; sp2_stock_bond_corr_regime_33029."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "QQQ", "IEF", "QLD", "SPY", "TQQQ"]
    trade_symbols = ["SMH", "QQQ", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lda', 'thr': 0.44, 'refit': 63}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 5, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF', 'TQQQ']}], 'risk_parity': False}
    overlays = []
