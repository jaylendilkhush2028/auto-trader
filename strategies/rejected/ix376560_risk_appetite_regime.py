"""Backlog idea #376560 (risk_appetite_regime). Generated from research/backlog.jsonl.

Each day rank a dozen stock, bond and gold ETFs by how risky they were and by how they did lately; hold stocks while the riskiest assets are winning (risk appetite) and step to bonds when money runs to the safest ones | slight adjustment: q 0.1 -> 0.06.
Why it might work: shifts in investors' appetite for risk move all assets at once in order of their riskiness, and a falling appetite index has come before stock sell-offs and contagion episodes.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376560
    family = "risk_appetite_regime"
    description = "Each day rank a dozen stock, bond and gold ETFs by how risky they were and by how they did lately; hold stocks while the riskiest assets are winning (risk appetite) and step to bonds when money runs to the safest ones | slight adjustment: q 0.1 -> 0.06."
    source = "Kumar & Persaud, 'Pure contagion and investors' shifting risk appetite' (Int'l Finance 2002, IMF WP 01/134); Misina, 'What does the risk-appetite index measure?' (Bank of Canada WP 2003-23) https://www.imf.org/en/Publications/WP/Issues/2016/12/30/Pure-Contagion-and-Investors-Shifting-Risk-Appetite-Analytical-Issues-and-Empirical-Evidence-15198"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "TLT", "SHY", "QLD"]
    trade_symbols = ["QLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'IEF', 'TLT', 'SHY'], 'risk_on': 'QLD', 'risk_off': 'cash', 'ret_n': 42, 'vol_n': 63, 'smooth': 1, 'mode': 'level', 'thr': -0.2, 'lookback': 504, 'q': 0.06, 'trend': 50, 'freq': 'D'}
    overlays = []
