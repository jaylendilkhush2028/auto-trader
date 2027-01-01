"""Backlog idea #430010 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_smh_spy_200_qld_ief; g_breadth_industries_200_50_tqqq_shy; ix372976_oil_shock_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430010
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_smh_spy_200_qld_ief; g_breadth_industries_200_50_tqqq_shy; ix372976_oil_shock_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "QLD", "IEF", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "SHY", "USO", "XLU"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "SHY", "XLU"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'oil_shock_regime', 'symbols': ['USO', 'QLD', 'XLU'], 'params': {'oil': 'USO', 'risk_on': 'QLD', 'risk_off': 'XLU', 'n': 5, 'skip': 0, 'signal': 'pct', 'thr': 0.2, 'lookback': 403, 'scale': False, 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLU']}], 'risk_parity': True}
    overlays = []
