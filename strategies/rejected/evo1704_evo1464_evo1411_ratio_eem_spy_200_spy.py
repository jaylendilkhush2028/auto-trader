"""Backlog idea #1704 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the EM/US (EEM/SPY) ratio is above its 200-day average: hold SPY, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: n 200 -> 300 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1704
    family = "ratio_regime"
    description = "Risk-on when the EM/US (EEM/SPY) ratio is above its 200-day average: hold SPY, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: n 200 -> 300 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["EEM", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'num': 'EEM', 'den': 'SPY', 'n': 300, 'risk_on': ['SPY'], 'risk_off': ['IEF']}
    overlays = ['crash_vol', 'market_trend']
