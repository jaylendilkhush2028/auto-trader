"""Backlog idea #30128 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: evo9743_evo9606_evo9510_g_sbcorr_xlk_tlt_21_200; sp1_ratio_regime_21903; sp1_wf_model_24893; sp1_ibs_reversion_21270.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30128
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: evo9743_evo9606_evo9510_g_sbcorr_xlk_tlt_21_200; sp1_ratio_regime_21903; sp1_wf_model_24893; sp1_ibs_reversion_21270."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "XLI", "XLU", "QQQ", "SHY", "SMH"]
    trade_symbols = ["XLK", "TLT", "QQQ", "SMH"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'SHY', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 52, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'gbm', 'min_train': 750}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.16, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
