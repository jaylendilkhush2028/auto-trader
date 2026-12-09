"""Backlog idea #7777 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when consumer discretionary rose over the last 40 days, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7777
    family = "lead_lag"
    description = "Hold QQQ when consumer discretionary rose over the last 40 days, else IEF"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XLY", "QQQ", "IEF"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'leader': 'XLY', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
