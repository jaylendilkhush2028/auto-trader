"""Backlog idea #8768 (lead_lag). Generated from research/backlog.jsonl.

Hold TQQQ when high-yield credit rose over the last 20 days, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8768
    family = "lead_lag"
    description = "Hold TQQQ when high-yield credit rose over the last 20 days, else IEF"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "TQQQ", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
