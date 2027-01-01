"""Backlog idea #438257 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_breadth_industries_200_50_upro_shy; ix376503_volume_reversal; sp23_seasonal_switch_432493; g_ratio_xly_xlp_200_upro_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438257
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_breadth_industries_200_50_upro_shy; ix376503_volume_reversal; sp23_seasonal_switch_432493; g_ratio_xly_xlp_200_upro_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "SHY", "SPY", "TQQQ", "IEF", "GLD", "TLT", "XLY", "XLP"]
    trade_symbols = ["UPRO", "SHY", "TQQQ", "SPY", "IEF", "GLD", "TLT"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'volume_reversal', 'symbols': ['SPY', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'k': 2, 'vol_n': 20, 'hi': 1.2, 'lo': 0.7, 'move': 0.01, 'mode': 'filter', 'hold': 1, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'seasonal_switch', 'symbols': ['SPY', 'IEF', 'GLD', 'TLT', 'SHY'], 'params': {'risky': ['SPY'], 'safe': ['SHY'], 'months': [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'UPRO', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
