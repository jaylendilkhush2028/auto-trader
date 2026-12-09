"""Backlog idea #38749 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_23339; evo9952_evo9749_g_ibs_smh_0p1_0p7_5_0; sp1_wf_model_27191.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38749
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_23339; evo9952_evo9749_g_ibs_smh_0p1_0p7_5_0; sp1_wf_model_27191."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "GLD", "IEF", "TQQQ", "SPY", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.225, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'linreg', 'thr': 0.44, 'refit': 252}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
