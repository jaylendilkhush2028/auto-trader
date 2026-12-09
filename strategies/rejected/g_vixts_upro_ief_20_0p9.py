"""Backlog idea #10567 (vix_term_structure). Generated from research/backlog.jsonl.

Hold UPRO while the 20-day average of VIX/VIX3M is below 0.9 (VIX curve in contango), else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10567
    family = "vix_term_structure"
    description = "Hold UPRO while the 20-day average of VIX/VIX3M is below 0.9 (VIX curve in contango), else IEF"
    source = "Fassas & Hourvouliades, 'VIX Futures as a Market Timing Indicator' (J. Risk Financial Mgmt 2019) https://ideas.repec.org/a/gam/jjrfmx/v12y2019i3p113-d244838.html"
    symbols = ["^VIX", "^VIX3M", "UPRO", "IEF"]
    trade_symbols = ["UPRO", "IEF"]
    params = {'n': 20, 'threshold': 0.9, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}
    overlays = []
