"""Backlog idea #14124 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when utilities (inverted) fell over the last 5 days, else TLT | variation: n 5 -> 8.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 14124
    family = "lead_lag"
    description = "Hold XLK when utilities (inverted) fell over the last 5 days, else TLT | variation: n 5 -> 8."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XLU", "XLK", "TLT"]
    trade_symbols = ["XLK", "TLT"]
    params = {'leader': 'XLU', 'n': 8, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': True}
    overlays = []
