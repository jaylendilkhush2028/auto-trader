"""Backlog idea #519716 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_band_tqqq_200_0p03; g_lead_xlu_20_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519716
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_band_tqqq_200_0p03; g_lead_xlu_20_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLU", "QLD", "SHY"]
    trade_symbols = ["TQQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.03}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XLU', 'QLD', 'SHY'], 'params': {'leader': 'XLU', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': True}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
