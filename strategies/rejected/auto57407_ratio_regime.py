"""Backlog idea #57407 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold TQQQ, else IEF | variation: n 50 -> 35; n 35 -> 24; IEF -> GLD.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57407
    family = "ratio_regime"
    description = "Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold TQQQ, else IEF | variation: n 50 -> 35; n 35 -> 24; IEF -> GLD."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLI", "XLU", "TQQQ", "IEF", "SPY", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 24, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
