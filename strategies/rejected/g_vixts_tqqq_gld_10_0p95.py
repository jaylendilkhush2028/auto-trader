"""Backlog idea #10670 (vix_term_structure). Generated from research/backlog.jsonl.

Hold TQQQ while the 10-day average of VIX/VIX3M is below 0.95 (VIX curve in contango), else GLD
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10670
    family = "vix_term_structure"
    description = "Hold TQQQ while the 10-day average of VIX/VIX3M is below 0.95 (VIX curve in contango), else GLD"
    source = "Fassas & Hourvouliades, 'VIX Futures as a Market Timing Indicator' (J. Risk Financial Mgmt 2019) https://ideas.repec.org/a/gam/jjrfmx/v12y2019i3p113-d244838.html"
    symbols = ["^VIX", "^VIX3M", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'n': 10, 'threshold': 0.95, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = []
