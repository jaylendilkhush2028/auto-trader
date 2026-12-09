"""Backlog idea #30149 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ratio_iwm_spy_100_xlk_tlt; sp1_wf_model_27551; auto13953_vix_term_structure; sp1_lead_lag_23056.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30149
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ratio_iwm_spy_100_xlk_tlt; sp1_wf_model_27551; auto13953_vix_term_structure; sp1_lead_lag_23056."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SPY", "XLK", "TLT", "SMH", "^VIX", "^VIX3M", "HYG", "QQQ", "IEF", "GLD", "TQQQ"]
    trade_symbols = ["XLK", "TLT", "SMH", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'XLK', 'TLT'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 100, 'risk_on': ['XLK'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lasso', 'refit': 63, 'min_train': 250}, 'overlays': [], 'trade_symbols': None}, {'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'SPY', 'TLT', 'SMH'], 'params': {'n': 20, 'threshold': 1.0, 'risk_on': ['SMH'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
