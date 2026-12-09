"""Backlog idea #7440 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the regional banks/SPY ratio is above its 100-day average: hold XLK, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7440
    family = "ratio_regime"
    description = "Risk-on when the regional banks/SPY ratio is above its 100-day average: hold XLK, else TLT"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["KRE", "SPY", "XLK", "TLT"]
    trade_symbols = ["XLK", "TLT"]
    params = {'num': 'KRE', 'den': 'SPY', 'n': 100, 'risk_on': ['XLK'], 'risk_off': ['TLT']}
    overlays = []
