"""Backlog idea #9754 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else SHY | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9754
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else SHY | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "XLK", "SHY", "SPY"]
    trade_symbols = ["XLK", "SHY"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['market_trend']
