"""Backlog idea #428246 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_200_sso_shy; g_lead_xly_20_tqqq_ief; ix369339_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428246
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_200_sso_shy; g_lead_xly_20_tqqq_ief; ix369339_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "SSO", "SHY", "XLY", "TQQQ", "IEF", "IWM", "SMH", "GLD"]
    trade_symbols = ["SSO", "SHY", "TQQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'lead_lag', 'symbols': ['XLY', 'TQQQ', 'IEF'], 'params': {'leader': 'XLY', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 42, 'lookback': 121, 'q': 0.48, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': ['crash_vol', 'kelly'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': True}
    overlays = []
