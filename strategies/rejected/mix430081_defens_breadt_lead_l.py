"""Backlog idea #430081 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix372948_defensive_lead_regime; g_breadth_style_200_50_qld_ief; g_lead_xlu_63_sso_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430081
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix372948_defensive_lead_regime; g_breadth_style_200_50_qld_ief; g_lead_xlu_63_sso_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLP", "XLU", "UPRO", "IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "QLD", "IEF", "SSO", "SHY"]
    trade_symbols = ["UPRO", "XLU", "QLD", "IEF", "SSO", "SHY"]
    params = {'parts': [{'family': 'defensive_lead_regime', 'symbols': ['QQQ', 'XLP', 'XLU', 'UPRO'], 'params': {'leader': 'XLP', 'market': 'QQQ', 'n': 32, 'smooth': 1, 'margin': 0.01, 'leader2': 'XLU', 'combine': 'any', 'risk_on': 'UPRO', 'risk_off': 'XLU', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'XLU']}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'QLD', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['XLU', 'SSO', 'SHY'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': True}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': False}
    overlays = []
