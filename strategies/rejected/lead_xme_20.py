"""Backlog idea #327 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when metals & mining rose over the last 20 days, else SHY on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 327
    family = "lead_lag"
    description = "Hold SPY when metals & mining rose over the last 20 days, else SHY on ."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XME", "SPY", "SHY"]
    trade_symbols = ["SPY", "SHY"]
    params = {'leader': 'XME', 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
