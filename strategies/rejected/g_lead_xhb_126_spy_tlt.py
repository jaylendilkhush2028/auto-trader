"""Backlog idea #6093 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when homebuilders rose over the last 126 days, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6093
    family = "lead_lag"
    description = "Hold SPY when homebuilders rose over the last 126 days, else TLT"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XHB", "SPY", "TLT"]
    trade_symbols = ["SPY", "TLT"]
    params = {'leader': 'XHB', 'n': 126, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'invert': False}
    overlays = []
