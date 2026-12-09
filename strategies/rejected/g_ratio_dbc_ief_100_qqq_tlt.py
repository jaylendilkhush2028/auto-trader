"""Backlog idea #5754 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the inflation (DBC/IEF) ratio is above its 100-day average: hold QQQ, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5754
    family = "ratio_regime"
    description = "Risk-on when the inflation (DBC/IEF) ratio is above its 100-day average: hold QQQ, else TLT"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["DBC", "IEF", "QQQ", "TLT"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'num': 'DBC', 'den': 'IEF', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}
    overlays = []
