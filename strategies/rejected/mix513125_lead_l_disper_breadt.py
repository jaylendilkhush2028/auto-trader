"""Backlog idea #513125 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_xrt_20_tqqq_shy; sp24_dispersion_rotation_497034; g_breadth_industries_200_50_sso_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513125
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_xrt_20_tqqq_shy; sp24_dispersion_rotation_497034; g_breadth_industries_200_50_sso_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IWM", "UPRO", "SMH", "XBI", "KRE", "XHB", "XME", "XOP", "IBB", "KBE", "ITB", "SSO"]
    trade_symbols = ["TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XRT', 'TQQQ', 'SHY'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IWM', 'SHY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'disp_n': 63, 'lookback': 1260, 'q': 0.3, 'mom_n': 126, 'skip': 8, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 1008, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': False}
    overlays = []
