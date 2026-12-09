"""Backlog idea #38672 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_32670; sp1_wf_model_24698.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38672
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_32670; sp1_wf_model_24698."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "IEF", "QLD", "SMH"]
    trade_symbols = ["QLD", "IEF", "SMH"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'IEF', 'n': 8, 'trend': 210}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lda', 'thr': 0.44}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
