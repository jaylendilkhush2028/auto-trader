"""Backlog idea #30193 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_23021; sp1_wf_model_24712.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30193
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_23021; sp1_wf_model_24712."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "GLD", "IEF", "UPRO", "SMH"]
    trade_symbols = ["UPRO", "IEF", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'UPRO'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'ensemble', 'refit': 504}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
