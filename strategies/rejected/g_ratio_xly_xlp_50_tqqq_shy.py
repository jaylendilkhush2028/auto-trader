"""Backlog idea #8627 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the cyclical/defensive (XLY/XLP) ratio is above its 50-day average: hold TQQQ, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8627
    family = "ratio_regime"
    description = "Risk-on when the cyclical/defensive (XLY/XLP) ratio is above its 50-day average: hold TQQQ, else SHY"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLY", "XLP", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = []
