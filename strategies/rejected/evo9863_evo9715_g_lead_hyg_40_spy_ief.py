"""Backlog idea #9863 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when high-yield credit rose over the last 40 days, else IEF | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9863
    family = "lead_lag"
    description = "Hold SPY when high-yield credit rose over the last 40 days, else IEF | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['crash_vol', 'market_trend']
