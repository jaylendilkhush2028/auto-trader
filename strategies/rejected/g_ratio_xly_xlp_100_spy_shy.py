"""Backlog idea #4300 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the cyclical/defensive (XLY/XLP) ratio is above its 100-day average: hold SPY, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4300
    family = "ratio_regime"
    description = "Risk-on when the cyclical/defensive (XLY/XLP) ratio is above its 100-day average: hold SPY, else SHY"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLY", "XLP", "SPY", "SHY"]
    trade_symbols = ["SPY", "SHY"]
    params = {'num': 'XLY', 'den': 'XLP', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['SHY']}
    overlays = []
