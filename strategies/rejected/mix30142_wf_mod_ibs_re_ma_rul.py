"""Backlog idea #30142 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_wf_model_26353; evo9749_g_ibs_smh_0p1_0p7_5_0; c5_ma_rule_qqq_sma_trend_200.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30142
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_wf_model_26353; evo9749_g_ibs_smh_0p1_0p7_5_0; c5_ma_rule_qqq_sma_trend_200."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "QQQ"]
    trade_symbols = ["SMH", "QQQ"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lasso', 'refit': 158}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ma_rule', 'symbols': ['QQQ'], 'params': {'kind': 'sma', 'mode': 'trend', 'n': 200}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
