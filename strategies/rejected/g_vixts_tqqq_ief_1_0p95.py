"""Backlog idea #10616 (vix_term_structure). Generated from research/backlog.jsonl.

Hold TQQQ while the 1-day average of VIX/VIX3M is below 0.95 (VIX curve in contango), else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10616
    family = "vix_term_structure"
    description = "Hold TQQQ while the 1-day average of VIX/VIX3M is below 0.95 (VIX curve in contango), else IEF"
    source = "Fassas & Hourvouliades, 'VIX Futures as a Market Timing Indicator' (J. Risk Financial Mgmt 2019) https://ideas.repec.org/a/gam/jjrfmx/v12y2019i3p113-d244838.html"
    symbols = ["^VIX", "^VIX3M", "TQQQ", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'n': 1, 'threshold': 0.95, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}
    overlays = []
