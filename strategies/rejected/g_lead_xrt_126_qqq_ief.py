"""Backlog idea #6484 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when retailers rose over the last 126 days, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6484
    family = "lead_lag"
    description = "Hold QQQ when retailers rose over the last 126 days, else IEF"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XRT", "QQQ", "IEF"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'leader': 'XRT', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
