"""Backlog idea #1604 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold QQQ, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: n 50 -> 25 | mutation: n 25 -> 38.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1604
    family = "ratio_regime"
    description = "Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold QQQ, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: n 50 -> 25 | mutation: n 25 -> 38."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "SPY"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 38, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = ['crash_vol']
