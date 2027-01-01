"""Backlog idea #431817 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix371170_breadth_regime; ix371175_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431817
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix371170_breadth_regime; ix371175_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "GLD", "QLD", "DIA", "TQQQ", "SHY"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'QLD'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.4, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 22, 'lookback': 315, 'q': 0.6, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
