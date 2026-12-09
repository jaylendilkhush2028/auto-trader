"""Backlog idea #43573 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto14018_lead_lag; sp1_wf_model_27201.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43573
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto14018_lead_lag; sp1_wf_model_27201."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "UPRO", "IEF", "TLT"]
    trade_symbols = ["UPRO", "TLT", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['SMH', 'UPRO', 'IEF', 'TLT'], 'params': {'leader': 'SMH', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'linreg', 'refit': 158, 'train': 1500}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
