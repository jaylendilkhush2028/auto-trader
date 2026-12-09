"""Backlog idea #43577 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_28662; g_breadth_industries_200_50_qld_shy; sp1_lead_lag_21699; ix31473_wf_model.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43577
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_28662; g_breadth_industries_200_50_qld_shy; sp1_lead_lag_21699; ix31473_wf_model."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QLD", "SHY", "HYG", "IEF", "SPY", "SSO"]
    trade_symbols = ["QQQ", "GLD", "QLD", "SHY", "SSO", "IEF", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 504, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'SSO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'ensemble', 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
