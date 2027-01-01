"""Backlog idea #371184 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the homebuilders/SPY ratio is above its 200-day average: hold QQQ, else SHY | slight adjustment: n 200 -> 160.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371184
    family = "ratio_regime"
    description = "Risk-on when the homebuilders/SPY ratio is above its 200-day average: hold QQQ, else SHY | slight adjustment: n 200 -> 160."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XHB", "SPY", "QQQ", "SHY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'num': 'XHB', 'den': 'SPY', 'n': 160, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}
    overlays = []
