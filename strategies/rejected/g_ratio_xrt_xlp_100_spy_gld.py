"""Backlog idea #7998 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the retail/staples (XRT/XLP) ratio is above its 100-day average: hold SPY, else GLD
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7998
    family = "ratio_regime"
    description = "Risk-on when the retail/staples (XRT/XLP) ratio is above its 100-day average: hold SPY, else GLD"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XRT", "XLP", "SPY", "GLD"]
    trade_symbols = ["SPY", "GLD"]
    params = {'num': 'XRT', 'den': 'XLP', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['GLD']}
    overlays = []
