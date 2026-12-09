"""Backlog idea #55219 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_wf_model_26883; sp1_lead_lag_23208; sp1_ibs_reversion_20290 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55219
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_wf_model_26883; sp1_lead_lag_23208; sp1_ibs_reversion_20290 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "HYG", "XLK", "IEF", "QLD", "TLT", "SPY"]
    trade_symbols = ["SMH", "QLD", "TLT"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'gbm', 'thr': 0.275, 'refit': 189}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'QLD', 'TLT', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
