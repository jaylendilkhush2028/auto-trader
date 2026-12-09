"""Backlog idea #45824 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_21997; g_ratio_xli_xlu_200_upro_shy; sp1_wf_model_26159.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45824
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_21997; g_ratio_xli_xlu_200_upro_shy; sp1_wf_model_26159."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "TLT", "SPY", "IEF", "SMH", "TQQQ", "XLI", "XLU", "UPRO", "SHY", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "UPRO", "SHY", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'SMH', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'UPRO', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'wf_model', 'symbols': ['QLD'], 'params': {'model': 'lasso', 'min_train': 750, 'refit': 158}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
