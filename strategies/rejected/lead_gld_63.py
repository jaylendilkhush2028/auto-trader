"""Backlog idea #786 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when gold (inverted) rose (fell) over the last 63 days, else SHY on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 786
    family = "lead_lag"
    description = "Hold SPY when gold (inverted) rose (fell) over the last 63 days, else SHY on ."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["GLD", "SPY", "SHY"]
    trade_symbols = ["SPY", "SHY"]
    params = {'leader': 'GLD', 'n': 63, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'invert': True}
    overlays = []
