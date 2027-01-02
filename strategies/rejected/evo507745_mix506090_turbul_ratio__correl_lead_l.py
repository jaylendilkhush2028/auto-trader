"""Backlog idea #507745 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp24_turbulence_regime_498119; g_ratio_xhb_spy_200_sso_shy; ix429360_correlation_regime; g_lead_lqd_63_tqqq_ief | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507745
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp24_turbulence_regime_498119; g_ratio_xhb_spy_200_sso_shy; ix429360_correlation_regime; g_lead_lqd_63_tqqq_ief | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "HYG", "LQD", "TLT", "QQQ", "GLD", "XHB", "SSO", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "TQQQ"]
    trade_symbols = ["QQQ", "GLD", "SSO", "SHY", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'QQQ', 'GLD'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 252, 'smooth': 1, 'rank_n': 756, 'off_q': 0.75, 'on_q': 0.55, 'risk_on': 'QQQ', 'risk_off': 'GLD', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = ['market_trend']
