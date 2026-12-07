"""Backlog idea #228 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when small caps rose over the last 20 days, else SHY on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 228
    family = "lead_lag"
    description = "Hold SPY when small caps rose over the last 20 days, else SHY on ."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["IWM", "SPY", "SHY"]
    trade_symbols = ["SPY", "SHY"]
    params = {'leader': 'IWM', 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
