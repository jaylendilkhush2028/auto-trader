"""Backlog idea #519748 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp24_turbulence_regime_498298; g_breadth_industries_200_50_qld_shy; g_lead_hyg_20_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519748
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp24_turbulence_regime_498298; g_breadth_industries_200_50_qld_shy; g_lead_hyg_20_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "EFA", "EEM", "SMH", "IEF", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QLD", "SHY", "HYG"]
    trade_symbols = ["SMH", "IEF", "QLD", "SHY"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'SMH', 'IEF'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 504, 'smooth': 1, 'rank_n': 504, 'off_q': 0.8, 'on_q': 0.8, 'risk_on': 'SMH', 'risk_off': 'IEF', 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
