"""Backlog idea #43619 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix31499_wf_model; sp1_lead_lag_23089.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43619
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix31499_wf_model; sp1_lead_lag_23089."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "HYG", "XLK", "IEF", "SPY", "XLY", "TQQQ"]
    trade_symbols = ["SMH", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'poly_logistic', 'refit': 101, 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'XLY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
