"""Backlog idea #234770 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp11_dispersion_rotation_132468; g_lead_lqd_20_sso_ief; g_ratio_xly_xlp_50_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234770
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp11_dispersion_rotation_132468; g_lead_lqd_20_sso_ief; g_ratio_xly_xlp_50_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY", "LQD", "IEF", "TQQQ", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'GLD', 'disp_n': 12, 'lookback': 756, 'q': 0.45, 'mom_n': 252, 'skip': 0, 'top_k': 4, 'high_mode': 'index', 'rev_n': 504, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO']}, {'family': 'lead_lag', 'symbols': ['LQD', 'SSO', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'SHY'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
