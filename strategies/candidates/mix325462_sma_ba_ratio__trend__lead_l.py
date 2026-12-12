"""Backlog idea #325462 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_band_tqqq_200_0p05; g_ratio_xhb_spy_200_sso_ief; sp18_trend_and_vol_214392; sp16_lead_lag_189570.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325462
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_band_tqqq_200_0p05; g_ratio_xhb_spy_200_sso_ief; sp18_trend_and_vol_214392; sp16_lead_lag_189570."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XHB", "SPY", "SSO", "IEF", "QQQ", "GLD", "HYG", "XLK", "SHY", "DIA"]
    trade_symbols = ["TQQQ", "SSO", "IEF", "QQQ", "GLD"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 22, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'IEF', 'DIA', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
