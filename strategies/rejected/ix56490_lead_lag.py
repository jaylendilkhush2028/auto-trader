"""Backlog idea #56490 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else SHY | slight adjustment: n 40 -> 64.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 56490
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else SHY | slight adjustment: n 40 -> 64."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "XLK", "SHY", "SPY", "XLY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'HYG', 'n': 64, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['market_trend']
