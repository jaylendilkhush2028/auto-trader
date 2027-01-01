"""Backlog idea #371132 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else TLT | slight adjustment: n 30 -> 38.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371132
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else TLT | slight adjustment: n 30 -> 38."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "XLK", "TLT", "SPY", "SHY", "GLD"]
    trade_symbols = ["XLK", "GLD"]
    params = {'leader': 'HYG', 'n': 38, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['crash_vol', 'market_trend']
