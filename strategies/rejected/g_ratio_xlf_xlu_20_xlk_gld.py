"""Backlog idea #7230 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the financials/utilities (XLF/XLU) ratio is above its 20-day average: hold XLK, else GLD
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7230
    family = "ratio_regime"
    description = "Risk-on when the financials/utilities (XLF/XLU) ratio is above its 20-day average: hold XLK, else GLD"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLF", "XLU", "XLK", "GLD"]
    trade_symbols = ["XLK", "GLD"]
    params = {'num': 'XLF', 'den': 'XLU', 'n': 20, 'risk_on': ['XLK'], 'risk_off': ['GLD']}
    overlays = []
