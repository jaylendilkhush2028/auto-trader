"""Backlog idea #6309 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the breakeven inflation (TIP/IEF) ratio is above its 200-day average: hold XLK, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6309
    family = "ratio_regime"
    description = "Risk-on when the breakeven inflation (TIP/IEF) ratio is above its 200-day average: hold XLK, else SHY"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["TIP", "IEF", "XLK", "SHY"]
    trade_symbols = ["XLK", "SHY"]
    params = {'num': 'TIP', 'den': 'IEF', 'n': 200, 'risk_on': ['XLK'], 'risk_off': ['SHY']}
    overlays = []
