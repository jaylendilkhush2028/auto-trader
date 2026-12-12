"""Backlog idea #325352 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp14_correlation_regime_166978; sp18_sma_switch_213848; sp18_trend_and_vol_214339; g_ratio_xhb_spy_50_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325352
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp14_correlation_regime_166978; sp18_sma_switch_213848; sp18_trend_and_vol_214339; g_ratio_xhb_spy_50_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "TQQQ", "QQQ", "GLD", "SPY", "QLD", "XHB", "SSO", "IEF"]
    trade_symbols = ["TQQQ", "XLK", "GLD", "QQQ", "SSO", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 202, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'XLK', 'SPY', 'QLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'atr_size'], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 30, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
