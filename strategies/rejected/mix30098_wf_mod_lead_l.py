"""Backlog idea #30098 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_wf_model_25993; sp1_lead_lag_22519.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30098
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_wf_model_25993; sp1_lead_lag_22519."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "HYG", "QQQ", "SHY", "SPY", "IEF"]
    trade_symbols = ["SMH", "QQQ", "SHY"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lasso', 'thr': 0.44, 'refit': 252}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF'], 'params': {'leader': 'HYG', 'n': 118, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
