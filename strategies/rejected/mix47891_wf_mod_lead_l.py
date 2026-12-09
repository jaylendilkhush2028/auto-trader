"""Backlog idea #47891 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix31499_wf_model; sp1_lead_lag_23404.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47891
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix31499_wf_model; sp1_lead_lag_23404."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "HYG", "QQQ", "IEF", "SPY", "QLD"]
    trade_symbols = ["SMH", "QLD", "IEF"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'poly_logistic', 'refit': 101, 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
