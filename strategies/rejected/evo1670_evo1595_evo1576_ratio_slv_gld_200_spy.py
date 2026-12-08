"""Backlog idea #1670 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the silver/gold ratio is above its 200-day average: hold SPY, else IEF on  | mutation: n 200 -> 100 | mutation: n 100 -> 150 | mutation: add overlay (half size in high-volatility markets).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1670
    family = "ratio_regime"
    description = "Risk-on when the silver/gold ratio is above its 200-day average: hold SPY, else IEF on  | mutation: n 200 -> 100 | mutation: n 100 -> 150 | mutation: add overlay (half size in high-volatility markets)."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["SLV", "GLD", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'num': 'SLV', 'den': 'GLD', 'n': 150, 'risk_on': ['SPY'], 'risk_off': ['IEF']}
    overlays = ['crash_vol']
