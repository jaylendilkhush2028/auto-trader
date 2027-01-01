"""Backlog idea #378207 (risk_appetite_regime). Generated from research/backlog.jsonl.

Each day rank a dozen stock, bond and gold ETFs by how risky they were and by how they did lately; hold stocks while the riskiest assets are winning (risk appetite) and step to bonds when money runs to the safest ones | slight adjustment: vol_n 252 -> 315.
Why it might work: shifts in investors' appetite for risk move all assets at once in order of their riskiness, and a falling appetite index has come before stock sell-offs and contagion episodes.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378207
    family = "risk_appetite_regime"
    description = "Each day rank a dozen stock, bond and gold ETFs by how risky they were and by how they did lately; hold stocks while the riskiest assets are winning (risk appetite) and step to bonds when money runs to the safest ones | slight adjustment: vol_n 252 -> 315."
    source = "Kumar & Persaud, 'Pure contagion and investors' shifting risk appetite' (Int'l Finance 2002, IMF WP 01/134); Misina, 'What does the risk-appetite index measure?' (Bank of Canada WP 2003-23) https://www.imf.org/en/Publications/WP/Issues/2016/12/30/Pure-Contagion-and-Investors-Shifting-Risk-Appetite-Analytical-Issues-and-Empirical-Evidence-15198"
    symbols = ["SPY", "QQQ", "IWM", "EEM", "HYG", "IEF", "TLT", "SHY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY'], 'risk_on': 'QQQ', 'risk_off': 'SHY', 'ret_n': 5, 'vol_n': 315, 'smooth': 21, 'mode': 'quantile', 'thr': -0.2, 'lookback': 504, 'q': 0.1, 'trend': 100, 'freq': 'W'}
    overlays = []
