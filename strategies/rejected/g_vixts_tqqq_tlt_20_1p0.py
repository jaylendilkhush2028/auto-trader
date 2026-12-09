"""Backlog idea #10659 (vix_term_structure). Generated from research/backlog.jsonl.

Hold TQQQ while the 20-day average of VIX/VIX3M is below 1.0 (VIX curve in contango), else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10659
    family = "vix_term_structure"
    description = "Hold TQQQ while the 20-day average of VIX/VIX3M is below 1.0 (VIX curve in contango), else TLT"
    source = "Fassas & Hourvouliades, 'VIX Futures as a Market Timing Indicator' (J. Risk Financial Mgmt 2019) https://ideas.repec.org/a/gam/jjrfmx/v12y2019i3p113-d244838.html"
    symbols = ["^VIX", "^VIX3M", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'n': 20, 'threshold': 1.0, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}
    overlays = []
