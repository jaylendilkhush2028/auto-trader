"""Backlog idea #4410 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the cyclical/defensive (XLY/XLP) ratio is above its 100-day average: hold QQQ, else GLD
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4410
    family = "ratio_regime"
    description = "Risk-on when the cyclical/defensive (XLY/XLP) ratio is above its 100-day average: hold QQQ, else GLD"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLY", "XLP", "QQQ", "GLD"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'num': 'XLY', 'den': 'XLP', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = []
