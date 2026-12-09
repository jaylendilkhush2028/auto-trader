"""Backlog idea #45750 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_22288; sp1_wf_model_24688.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45750
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_22288; sp1_wf_model_24688."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "SHY", "TLT", "SMH"]
    trade_symbols = ["XLK", "TLT", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'SHY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lda', 'thr': 0.44, 'refit': 63}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
