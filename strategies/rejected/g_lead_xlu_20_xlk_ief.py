"""Backlog idea #8075 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when utilities (inverted) fell over the last 20 days, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8075
    family = "lead_lag"
    description = "Hold XLK when utilities (inverted) fell over the last 20 days, else IEF"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XLU", "XLK", "IEF"]
    trade_symbols = ["XLK", "IEF"]
    params = {'leader': 'XLU', 'n': 20, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': True}
    overlays = []
