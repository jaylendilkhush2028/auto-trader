"""Backlog idea #8802 (lead_lag). Generated from research/backlog.jsonl.

Hold QLD when high-yield credit rose over the last 63 days, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8802
    family = "lead_lag"
    description = "Hold QLD when high-yield credit rose over the last 63 days, else SHY"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "QLD", "SHY"]
    trade_symbols = ["QLD", "SHY"]
    params = {'leader': 'HYG', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
