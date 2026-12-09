"""Backlog idea #9901 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else TLT | mutation: add overlay (half size in high-volatility markets) | mutation: n 40 -> 20.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9901
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else TLT | mutation: add overlay (half size in high-volatility markets) | mutation: n 40 -> 20."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "QQQ", "TLT", "SPY"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'leader': 'HYG', 'n': 20, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['crash_vol']
