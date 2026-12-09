"""Backlog idea #45713 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_23404; sp1_wf_model_27517; sp1_ibs_reversion_19308.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45713
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_23404; sp1_wf_model_27517; sp1_ibs_reversion_19308."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "QLD", "SMH", "TQQQ"]
    trade_symbols = ["QLD", "IEF", "SMH", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'ridge', 'thr': 0.385}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.438, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
