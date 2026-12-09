"""Backlog idea #39618 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_21688; sp1_wf_model_27119.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39618
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_21688; sp1_wf_model_27119."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "TQQQ", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 48, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'linreg', 'train': 2000, 'min_train': 350}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
