"""Backlog idea #7726 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when consumer discretionary rose over the last 10 days, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7726
    family = "lead_lag"
    description = "Hold QQQ when consumer discretionary rose over the last 10 days, else TLT"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XLY", "QQQ", "TLT"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'leader': 'XLY', 'n': 10, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = []
