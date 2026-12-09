"""Backlog idea #8085 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when utilities (inverted) fell over the last 40 days, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8085
    family = "lead_lag"
    description = "Hold QQQ when utilities (inverted) fell over the last 40 days, else SHY"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XLU", "QQQ", "SHY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'leader': 'XLU', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': True}
    overlays = []
