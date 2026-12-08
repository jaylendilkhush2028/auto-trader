"""Backlog idea #1793 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the regional banks/SPY ratio is above its 50-day average: hold QQQ, else IEF on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1793
    family = "ratio_regime"
    description = "Risk-on when the regional banks/SPY ratio is above its 50-day average: hold QQQ, else IEF on ."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["KRE", "SPY", "QQQ", "IEF"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'num': 'KRE', 'den': 'SPY', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = []
