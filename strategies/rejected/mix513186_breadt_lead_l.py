"""Backlog idea #513186 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_breadth_countries_200_50_qld_ief; g_lead_hyg_20_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513186
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_breadth_countries_200_50_qld_ief; g_lead_hyg_20_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "QLD", "IEF", "HYG"]
    trade_symbols = ["QLD", "IEF"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'QLD', 'IEF'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
