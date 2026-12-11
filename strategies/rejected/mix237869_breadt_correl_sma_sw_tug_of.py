"""Backlog idea #237869 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_breadth_industries_200_50_sso_shy; auto57239_correlation_regime; sp12_sma_switch_142906; sp11_tug_of_war_regime_133572.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 237869
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_breadth_industries_200_50_sso_shy; auto57239_correlation_regime; sp12_sma_switch_142906; sp11_tug_of_war_regime_133572."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TQQQ", "QQQ", "TLT", "IWM"]
    trade_symbols = ["SSO", "SHY", "TQQQ", "GLD", "QQQ"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SHY', 'SPY', 'GLD'], 'params': {'on': 'QQQ', 'n': 300, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'tug_of_war_regime', 'symbols': ['IWM', 'QQQ', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 63, 'mode': 'divergence', 'ma': 200, 'thr': 0.0, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
