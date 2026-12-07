"""Backlog idea #174 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when junk/IG (HYG/LQD) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 174
    family = "ratio_regime"
    description = "Risk-on when junk/IG (HYG/LQD) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on ."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["HYG", "LQD", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'num': 'HYG', 'den': 'LQD', 'n': 50, 'risk_on': ['SPY'], 'risk_off': ['IEF']}
    overlays = ['market_trend']
