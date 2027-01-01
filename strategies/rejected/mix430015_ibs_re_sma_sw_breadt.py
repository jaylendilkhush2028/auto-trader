"""Backlog idea #430015 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix372974_ibs_reversion; ix372969_sma_switch; g_breadth_industries_200_50_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430015
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix372974_ibs_reversion; ix372969_sma_switch; g_breadth_industries_200_50_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "QQQ", "TQQQ", "GLD", "XLK", "SPY", "QLD", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO", "IEF"]
    trade_symbols = ["SMH", "QLD", "GLD", "SSO", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'XLK', 'SPY', 'QLD'], 'params': {'on': 'QQQ', 'n': 94, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'scale_out', 'chandelier'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': True}
    overlays = []
