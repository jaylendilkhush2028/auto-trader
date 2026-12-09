"""Backlog idea #47771 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp4_ibs_reversion_43488; sp1_lead_lag_21908; sp1_wf_model_27147.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47771
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp4_ibs_reversion_43488; sp1_lead_lag_21908; sp1_wf_model_27147."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "HYG", "XLK", "TLT", "SHY", "QLD"]
    trade_symbols = ["TQQQ", "QLD", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 2, 'trend': 0}, 'overlays': ['time_exit', 'crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'SHY', 'QLD'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'wf_model', 'symbols': ['TQQQ'], 'params': {'model': 'ensemble', 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
