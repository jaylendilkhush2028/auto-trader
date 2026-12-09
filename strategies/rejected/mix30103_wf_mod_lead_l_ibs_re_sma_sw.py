"""Backlog idea #30103 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_wf_model_24830; sp1_lead_lag_24480; sp1_ibs_reversion_19062; g_lrs_qqq_250_qqq_gld.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30103
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_wf_model_24830; sp1_lead_lag_24480; sp1_ibs_reversion_19062; g_lrs_qqq_250_qqq_gld."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "LQD", "IEF", "SHY", "SPY", "SMH", "QLD", "QQQ", "GLD"]
    trade_symbols = ["XLK", "QLD", "SHY", "QQQ", "GLD"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['XLK'], 'params': {'model': 'svm', 'refit': 101}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'SHY', 'SPY', 'SMH', 'QLD'], 'params': {'leader': 'LQD', 'n': 45, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.14, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD'], 'params': {'on': 'QQQ', 'n': 250, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
