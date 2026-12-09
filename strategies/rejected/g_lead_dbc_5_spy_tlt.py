"""Backlog idea #7852 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when commodities (inverted) fell over the last 5 days, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7852
    family = "lead_lag"
    description = "Hold SPY when commodities (inverted) fell over the last 5 days, else TLT"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["DBC", "SPY", "TLT"]
    trade_symbols = ["SPY", "TLT"]
    params = {'leader': 'DBC', 'n': 5, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'invert': True}
    overlays = []
