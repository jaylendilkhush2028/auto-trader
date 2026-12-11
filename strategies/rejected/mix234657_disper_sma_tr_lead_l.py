"""Backlog idea #234657 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp11_dispersion_rotation_132331; g_sma_tqqq_200_w; g_lead_lqd_63_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234657
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp11_dispersion_rotation_132331; g_sma_tqqq_200_w; g_lead_lqd_63_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY", "TLT", "TQQQ", "LQD", "QLD", "IEF"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "TQQQ", "QLD", "IEF"]
    params = {'parts': [{'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'SPY', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'TLT', 'disp_n': 21, 'lookback': 756, 'q': 0.6, 'mom_n': 403, 'skip': 0, 'top_k': 4, 'high_mode': 'index', 'rev_n': 504, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLP', 'XLI', 'XLU', 'XLB']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
