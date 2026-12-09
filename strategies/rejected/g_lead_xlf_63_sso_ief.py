"""Backlog idea #8424 (lead_lag). Generated from research/backlog.jsonl.

Hold SSO when financials rose over the last 63 days, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8424
    family = "lead_lag"
    description = "Hold SSO when financials rose over the last 63 days, else IEF"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XLF", "SSO", "IEF"]
    trade_symbols = ["SSO", "IEF"]
    params = {'leader': 'XLF', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
