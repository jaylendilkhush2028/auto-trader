"""Backlog idea #372905 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the regional banks/SPY ratio is above its 50-day average: hold SSO, else IEF | slight adjustment: n 50 -> 40.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372905
    family = "ratio_regime"
    description = "Risk-on when the regional banks/SPY ratio is above its 50-day average: hold SSO, else IEF | slight adjustment: n 50 -> 40."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["KRE", "SPY", "SSO", "IEF"]
    trade_symbols = ["SSO", "IEF"]
    params = {'num': 'KRE', 'den': 'SPY', 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['IEF']}
    overlays = []
