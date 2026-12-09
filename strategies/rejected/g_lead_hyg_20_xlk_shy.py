"""Backlog idea #5268 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 20 days, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5268
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 20 days, else SHY"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "XLK", "SHY"]
    trade_symbols = ["XLK", "SHY"]
    params = {'leader': 'HYG', 'n': 20, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
