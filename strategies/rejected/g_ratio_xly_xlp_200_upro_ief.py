"""Backlog idea #8679 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the cyclical/defensive (XLY/XLP) ratio is above its 200-day average: hold UPRO, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8679
    family = "ratio_regime"
    description = "Risk-on when the cyclical/defensive (XLY/XLP) ratio is above its 200-day average: hold UPRO, else IEF"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLY", "XLP", "UPRO", "IEF"]
    trade_symbols = ["UPRO", "IEF"]
    params = {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}
    overlays = []
