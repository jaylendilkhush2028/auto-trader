"""Backlog idea #30205 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_wf_model_24576; sp1_lead_lag_23940.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30205
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_wf_model_24576; sp1_lead_lag_23940."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "HYG", "XLK", "IEF", "SPY"]
    trade_symbols = ["SMH", "XLK", "IEF"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'svm', 'refit': 63}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven', 'crash_vol'], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': True}
    overlays = []
