"""Backlog idea #176 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when semis/SPY is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 176
    family = "ratio_regime"
    description = "Risk-on when semis/SPY is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on ."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["SMH", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'num': 'SMH', 'den': 'SPY', 'n': 50, 'risk_on': ['SPY'], 'risk_off': ['IEF']}
    overlays = ['market_trend']
