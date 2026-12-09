"""Backlog idea #53571 (lead_lag). Generated from research/backlog.jsonl.

Hold TQQQ when IG credit rose over the last 63 days, else SHY | variation: n 79 -> 118.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53571
    family = "lead_lag"
    description = "Hold TQQQ when IG credit rose over the last 63 days, else SHY | variation: n 79 -> 118."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["LQD", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'LQD', 'n': 118, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['crash_vol']
