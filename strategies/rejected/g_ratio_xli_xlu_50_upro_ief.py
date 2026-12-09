"""Backlog idea #8999 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold UPRO, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8999
    family = "ratio_regime"
    description = "Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold UPRO, else IEF"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLI", "XLU", "UPRO", "IEF"]
    trade_symbols = ["UPRO", "IEF"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}
    overlays = []
