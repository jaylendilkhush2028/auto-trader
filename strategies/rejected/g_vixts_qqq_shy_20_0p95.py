"""Backlog idea #10151 (vix_term_structure). Generated from research/backlog.jsonl.

Hold QQQ while the 20-day average of VIX/VIX3M is below 0.95 (VIX curve in contango), else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10151
    family = "vix_term_structure"
    description = "Hold QQQ while the 20-day average of VIX/VIX3M is below 0.95 (VIX curve in contango), else SHY"
    source = "Fassas & Hourvouliades, 'VIX Futures as a Market Timing Indicator' (J. Risk Financial Mgmt 2019) https://ideas.repec.org/a/gam/jjrfmx/v12y2019i3p113-d244838.html"
    symbols = ["^VIX", "^VIX3M", "QQQ", "SHY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'n': 20, 'threshold': 0.95, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}
    overlays = []
