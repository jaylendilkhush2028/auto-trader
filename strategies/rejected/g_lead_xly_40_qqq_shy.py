"""Backlog idea #7774 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when consumer discretionary rose over the last 40 days, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7774
    family = "lead_lag"
    description = "Hold QQQ when consumer discretionary rose over the last 40 days, else SHY"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XLY", "QQQ", "SHY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'leader': 'XLY', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
