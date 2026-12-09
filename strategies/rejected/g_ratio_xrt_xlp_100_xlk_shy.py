"""Backlog idea #8019 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the retail/staples (XRT/XLP) ratio is above its 100-day average: hold XLK, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8019
    family = "ratio_regime"
    description = "Risk-on when the retail/staples (XRT/XLP) ratio is above its 100-day average: hold XLK, else SHY"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XRT", "XLP", "XLK", "SHY"]
    trade_symbols = ["XLK", "SHY"]
    params = {'num': 'XRT', 'den': 'XLP', 'n': 100, 'risk_on': ['XLK'], 'risk_off': ['SHY']}
    overlays = []
