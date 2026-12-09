"""Backlog idea #55330 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto53410_stock_bond_corr_regime; sp1_lead_lag_23069; sp1_wf_model_25991.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55330
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto53410_stock_bond_corr_regime; sp1_lead_lag_23069; sp1_wf_model_25991."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "UPRO", "HYG", "IEF", "QLD", "SMH"]
    trade_symbols = ["UPRO", "TLT", "QLD", "IEF", "SMH"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'UPRO'], 'params': {'eq': 'UPRO', 'bond': 'TLT', 'n': 6, 'trend': 140}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lda', 'thr': 0.44}, 'overlays': ['market_trend'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
