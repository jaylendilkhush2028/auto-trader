"""Backlog idea #3053 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when financials rose over the last 40 days, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3053
    family = "lead_lag"
    description = "Hold SPY when financials rose over the last 40 days, else TLT"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["XLF", "SPY", "TLT"]
    trade_symbols = ["SPY", "TLT"]
    params = {'leader': 'XLF', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'invert': False}
    overlays = []
