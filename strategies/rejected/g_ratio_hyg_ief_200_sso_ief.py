"""Backlog idea #8423 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the credit (HYG/IEF) ratio is above its 200-day average: hold SSO, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8423
    family = "ratio_regime"
    description = "Risk-on when the credit (HYG/IEF) ratio is above its 200-day average: hold SSO, else IEF"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["HYG", "IEF", "SSO"]
    trade_symbols = ["SSO", "IEF"]
    params = {'num': 'HYG', 'den': 'IEF', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['IEF']}
    overlays = []
