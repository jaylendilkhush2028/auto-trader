"""Backlog idea #8312 (lead_lag). Generated from research/backlog.jsonl.

Hold SSO when financials rose over the last 20 days, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8312
    family = "lead_lag"
    description = "Hold SSO when financials rose over the last 20 days, else SHY"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XLF", "SSO", "SHY"]
    trade_symbols = ["SSO", "SHY"]
    params = {'leader': 'XLF', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
