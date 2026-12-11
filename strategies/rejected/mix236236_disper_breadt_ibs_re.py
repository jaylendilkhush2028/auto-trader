"""Backlog idea #236236 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp11_dispersion_rotation_132794; g_breadth_countries_200_50_qld_ief; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236236
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp11_dispersion_rotation_132794; g_breadth_countries_200_50_qld_ief; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY", "EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "QLD", "IEF", "TQQQ"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "QLD", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'GLD', 'disp_n': 12, 'lookback': 756, 'q': 0.6, 'mom_n': 252, 'skip': 0, 'top_k': 3, 'high_mode': 'index', 'rev_n': 504, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO']}, {'family': 'breadth_regime', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'QLD', 'IEF'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
