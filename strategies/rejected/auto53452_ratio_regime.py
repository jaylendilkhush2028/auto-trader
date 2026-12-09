"""Backlog idea #53452 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold QQQ, else SHY | variation: n 50 -> 40.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53452
    family = "ratio_regime"
    description = "Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold QQQ, else SHY | variation: n 50 -> 40."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLI", "XLU", "QQQ", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = []
