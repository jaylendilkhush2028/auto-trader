"""Backlog idea #513254 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_ddc_qld_15_20; g_lead_hyg_20_upro_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513254
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_ddc_qld_15_20; g_lead_hyg_20_upro_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "HYG", "UPRO", "IEF"]
    trade_symbols = ["QLD", "UPRO", "IEF"]
    params = {'parts': [{'family': 'drawdown_control', 'symbols': ['QLD'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': True}
    overlays = []
