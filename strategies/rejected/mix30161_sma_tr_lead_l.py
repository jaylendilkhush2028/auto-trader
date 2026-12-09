"""Backlog idea #30161 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_sma_smh_200_d; sp1_lead_lag_23759.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30161
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_sma_smh_200_d; sp1_lead_lag_23759."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "HYG", "QQQ", "SHY", "SPY", "DIA"]
    trade_symbols = ["SMH", "SPY", "SHY"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['SMH'], 'params': {'n': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'DIA'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'SHY']}], 'risk_parity': True}
    overlays = []
