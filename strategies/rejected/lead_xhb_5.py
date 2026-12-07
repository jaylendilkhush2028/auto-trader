"""Backlog idea #767 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when homebuilders rose over the last 5 days, else SHY on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 767
    family = "lead_lag"
    description = "Hold SPY when homebuilders rose over the last 5 days, else SHY on ."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XHB", "SPY", "SHY"]
    trade_symbols = ["SPY", "SHY"]
    params = {'leader': 'XHB', 'n': 5, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
