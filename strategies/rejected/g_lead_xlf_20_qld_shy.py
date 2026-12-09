"""Backlog idea #8344 (lead_lag). Generated from research/backlog.jsonl.

Hold QLD when financials rose over the last 20 days, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8344
    family = "lead_lag"
    description = "Hold QLD when financials rose over the last 20 days, else SHY"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XLF", "QLD", "SHY"]
    trade_symbols = ["QLD", "SHY"]
    params = {'leader': 'XLF', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
