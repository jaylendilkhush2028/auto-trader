"""Backlog idea #7915 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when commodities (inverted) fell over the last 20 days, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7915
    family = "lead_lag"
    description = "Hold QQQ when commodities (inverted) fell over the last 20 days, else TLT"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["DBC", "QQQ", "TLT"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'leader': 'DBC', 'n': 20, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': True}
    overlays = []
