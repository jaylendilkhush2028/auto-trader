"""Backlog idea #236235 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_breadth_industries_200_50_upro_shy; g_ratio_xhb_spy_200_upro_ief; sp11_tug_of_war_regime_133587; g_bscaled_multi_200_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236235
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_breadth_industries_200_50_upro_shy; g_ratio_xhb_spy_200_upro_ief; sp11_tug_of_war_regime_133587; g_bscaled_multi_200_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "SHY", "SPY", "IEF", "DIA", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "TQQQ"]
    trade_symbols = ["UPRO", "SHY", "IEF", "DIA", "TQQQ"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'UPRO', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'tug_of_war_regime', 'symbols': ['DIA'], 'params': {'gauge': 'DIA', 'risk_on': 'DIA', 'risk_off': 'cash', 'n': 10, 'mode': 'divergence', 'ma': 50, 'thr': 0.02, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['DIA']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
