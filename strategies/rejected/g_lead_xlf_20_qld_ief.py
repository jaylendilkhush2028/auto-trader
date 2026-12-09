"""Backlog idea #8328 (lead_lag). Generated from research/backlog.jsonl.

Hold QLD when financials rose over the last 20 days, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8328
    family = "lead_lag"
    description = "Hold QLD when financials rose over the last 20 days, else IEF"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XLF", "QLD", "IEF"]
    trade_symbols = ["QLD", "IEF"]
    params = {'leader': 'XLF', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
