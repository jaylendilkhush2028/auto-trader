"""Backlog idea #565 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the credit (HYG/IEF) ratio is above its 200-day average: hold SPY, else IEF on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 565
    family = "ratio_regime"
    description = "Risk-on when the credit (HYG/IEF) ratio is above its 200-day average: hold SPY, else IEF on ."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["HYG", "IEF", "SPY"]
    trade_symbols = ["SPY", "IEF"]
    params = {'num': 'HYG', 'den': 'IEF', 'n': 200, 'risk_on': ['SPY'], 'risk_off': ['IEF']}
    overlays = []
