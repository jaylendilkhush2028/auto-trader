"""Backlog idea #519683 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_bscaled_industries_200_tqqq_shy; g_ratio_xrt_xlp_50_sso_ief; g_lead_lqd_20_sso_ief; sp24_dispersion_rotation_497639.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519683
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_bscaled_industries_200_tqqq_shy; g_ratio_xrt_xlp_50_sso_ief; g_lead_lqd_20_sso_ief; sp24_dispersion_rotation_497639."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "SHY", "XLP", "SSO", "IEF", "LQD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "SSO", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'SSO', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'SSO', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'cash', 'disp_n': 10, 'lookback': 252, 'q': 0.7, 'mom_n': 189, 'skip': 6, 'top_k': 6, 'high_mode': 'off', 'rev_n': 504, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}], 'risk_parity': True}
    overlays = []
