"""Backlog idea #430056 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_bscaled_multi_200_qld_ief; ix371155_tug_of_war_regime; g_lead_hyg_20_upro_shy; g_breadth_industries_200_50_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430056
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_bscaled_multi_200_qld_ief; ix371155_tug_of_war_regime; g_lead_hyg_20_upro_shy; g_breadth_industries_200_50_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "QLD", "SMH", "HYG", "UPRO", "SHY", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ"]
    trade_symbols = ["QLD", "IEF", "SMH", "GLD", "UPRO", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'tug_of_war_regime', 'symbols': ['IWM', 'QQQ', 'GLD', 'SMH'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 50, 'mode': 'divergence', 'ma': 200, 'thr': 0.0, 'trend': 80, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
