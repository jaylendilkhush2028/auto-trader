"""Backlog idea #4602 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when small caps rose over the last 40 days, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4602
    family = "lead_lag"
    description = "Hold XLK when small caps rose over the last 40 days, else IEF"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["IWM", "XLK", "IEF"]
    trade_symbols = ["XLK", "IEF"]
    params = {'leader': 'IWM', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
