"""Backlog idea #1891 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the cyclical/defensive (XLY/XLP) ratio is above its 200-day average: hold SPY, else IEF on  | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1891
    family = "ratio_regime"
    description = "Risk-on when the cyclical/defensive (XLY/XLP) ratio is above its 200-day average: hold SPY, else IEF on  | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLY", "XLP", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['SPY'], 'risk_off': ['IEF']}
    overlays = [['vol_target', {'target': 0.07}], 'market_trend']
