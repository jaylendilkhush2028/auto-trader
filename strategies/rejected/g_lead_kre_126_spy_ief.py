"""Backlog idea #7336 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when regional banks rose over the last 126 days, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7336
    family = "lead_lag"
    description = "Hold SPY when regional banks rose over the last 126 days, else IEF"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["KRE", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'leader': 'KRE', 'n': 126, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
