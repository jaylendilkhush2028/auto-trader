"""Backlog idea #43570 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_wf_model_24601; sp1_ibs_reversion_20909; sp1_lead_lag_23566.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43570
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_wf_model_24601; sp1_ibs_reversion_20909; sp1_lead_lag_23566."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "TQQQ", "HYG", "SPY", "IEF", "QLD", "XLK", "SSO"]
    trade_symbols = ["SMH", "TQQQ", "SSO", "IEF"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'ridge', 'thr': 0.44}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1, 'exit': 0.64, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF', 'QLD', 'XLK', 'SSO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
