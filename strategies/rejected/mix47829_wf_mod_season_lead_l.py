"""Backlog idea #47829 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_wf_model_26202; sp3_seasonal_switch_42917; sp1_lead_lag_21817.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47829
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_wf_model_26202; sp3_seasonal_switch_42917; sp1_lead_lag_21817."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "QQQ", "IEF", "TLT", "SPY", "HYG", "XLK", "UPRO", "QLD"]
    trade_symbols = ["SMH", "QQQ", "IEF"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'random_forest', 'thr': 0.385}, 'overlays': [], 'trade_symbols': None}, {'family': 'seasonal_switch', 'symbols': ['QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'risky': ['QQQ'], 'safe': ['IEF'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'UPRO', 'QLD', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
