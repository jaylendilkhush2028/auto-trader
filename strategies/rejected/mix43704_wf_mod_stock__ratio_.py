"""Backlog idea #43704 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_wf_model_24842; sp2_stock_bond_corr_regime_32571; g_ratio_iwm_spy_50_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43704
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_wf_model_24842; sp2_stock_bond_corr_regime_32571; g_ratio_iwm_spy_50_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "QQQ", "TLT", "TQQQ", "SPY", "IWM", "SSO", "IEF"]
    trade_symbols = ["SMH", "QQQ", "TLT", "TQQQ", "SSO", "IEF"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'random_forest', 'refit': 63, 'thr': 0.44}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'TQQQ', 'SPY'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 9, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'TQQQ']}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'SSO', 'IEF'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
