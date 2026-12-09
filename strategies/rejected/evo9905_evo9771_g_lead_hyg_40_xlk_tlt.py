"""Backlog idea #9905 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else TLT | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9905
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else TLT | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "XLK", "TLT"]
    trade_symbols = ["XLK", "TLT"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}
    overlays = [['vol_target', {'target': 0.07}]]
