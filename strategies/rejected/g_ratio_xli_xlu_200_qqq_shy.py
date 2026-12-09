"""Backlog idea #6831 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 200-day average: hold QQQ, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6831
    family = "ratio_regime"
    description = "Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 200-day average: hold QQQ, else SHY"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLI", "XLU", "QQQ", "SHY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 200, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}
    overlays = []
