"""Backlog idea #10183 (vix_term_structure). Generated from research/backlog.jsonl.

Hold QQQ while the 20-day average of VIX/VIX3M is below 1.0 (VIX curve in contango), else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10183
    family = "vix_term_structure"
    description = "Hold QQQ while the 20-day average of VIX/VIX3M is below 1.0 (VIX curve in contango), else TLT"
    source = "Fassas & Hourvouliades, 'VIX Futures as a Market Timing Indicator' (J. Risk Financial Mgmt 2019) https://ideas.repec.org/a/gam/jjrfmx/v12y2019i3p113-d244838.html"
    symbols = ["^VIX", "^VIX3M", "QQQ", "TLT"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'n': 20, 'threshold': 1.0, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}
    overlays = []
