"""Backlog idea #2916 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the credit (HYG/IEF) ratio is above its 100-day average: hold SPY, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2916
    family = "ratio_regime"
    description = "Risk-on when the credit (HYG/IEF) ratio is above its 100-day average: hold SPY, else TLT"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["HYG", "IEF", "SPY", "TLT"]
    trade_symbols = ["SPY", "TLT"]
    params = {'num': 'HYG', 'den': 'IEF', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}
    overlays = []
