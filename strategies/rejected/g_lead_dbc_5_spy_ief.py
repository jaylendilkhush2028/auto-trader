"""Backlog idea #7849 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when commodities (inverted) fell over the last 5 days, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7849
    family = "lead_lag"
    description = "Hold SPY when commodities (inverted) fell over the last 5 days, else IEF"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["DBC", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'leader': 'DBC', 'n': 5, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': True}
    overlays = []
