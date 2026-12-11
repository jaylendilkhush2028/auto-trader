"""Backlog idea #236211 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_breadth_industries_200_50_upro_shy; sp11_tug_of_war_regime_133582; g_lead_xly_20_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236211
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_breadth_industries_200_50_upro_shy; sp11_tug_of_war_regime_133582; g_lead_xly_20_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "SHY", "SPY", "QLD", "XLY", "TQQQ"]
    trade_symbols = ["UPRO", "SHY", "QLD", "TQQQ"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'tug_of_war_regime', 'symbols': ['SPY', 'QLD', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 10, 'mode': 'smi', 'ma': 50, 'thr': 0.0, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['XLY', 'TQQQ', 'SHY'], 'params': {'leader': 'XLY', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
