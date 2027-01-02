"""Backlog idea #513128 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_ddc_qld_15_20; g_ratio_smh_spy_200_tqqq_shy; g_breadth_industries_200_50_sso_shy; g_bscaled_multi_200_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513128
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_ddc_qld_15_20; g_ratio_smh_spy_200_tqqq_shy; g_breadth_industries_200_50_sso_shy; g_bscaled_multi_200_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "SMH", "SPY", "TQQQ", "SHY", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = ["QLD", "TQQQ", "SHY", "SSO"]
    params = {'parts': [{'family': 'drawdown_control', 'symbols': ['QLD'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'SHY'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
