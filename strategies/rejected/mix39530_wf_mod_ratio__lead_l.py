"""Backlog idea #39530 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_wf_model_24688; auto14014_ratio_regime; sp1_lead_lag_22471.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39530
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_wf_model_24688; auto14014_ratio_regime; sp1_lead_lag_22471."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLI", "XLU", "SPY", "IEF", "GLD", "UPRO", "LQD", "QQQ", "SHY", "TQQQ"]
    trade_symbols = ["SMH", "UPRO", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lda', 'thr': 0.44, 'refit': 63}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF', 'GLD', 'UPRO'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 38, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
