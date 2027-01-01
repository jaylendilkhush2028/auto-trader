"""Backlog idea #430085 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_bscaled_style_200_tqqq_ief; g_ratio_xrt_xlp_50_tqqq_shy; g_breadth_industries_200_50_upro_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430085
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_bscaled_style_200_tqqq_ief; g_ratio_xrt_xlp_50_tqqq_shy; g_breadth_industries_200_50_upro_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "TQQQ", "IEF", "XRT", "XLP", "SHY", "SMH", "XBI", "KRE", "XHB", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO"]
    trade_symbols = ["TQQQ", "IEF", "SHY", "UPRO"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'target': 'TQQQ', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'TQQQ', 'SHY'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': True}
    overlays = []
