"""Backlog idea #1454 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when small/large (IWM/SPY) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on  | mutation: n 50 -> 75 | mutation: n 75 -> 112 | mutation: add overlay (half size in high-volatility markets).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1454
    family = "ratio_regime"
    description = "Risk-on when small/large (IWM/SPY) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on  | mutation: n 50 -> 75 | mutation: n 75 -> 112 | mutation: add overlay (half size in high-volatility markets)."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["IWM", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'num': 'IWM', 'den': 'SPY', 'n': 112, 'risk_on': ['SPY'], 'risk_off': ['IEF']}
    overlays = ['market_trend', 'crash_vol']
