"""Backlog idea #1723 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when high-yield credit rose over the last 20 days, else SHY on  | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1723
    family = "lead_lag"
    description = "Hold SPY when high-yield credit rose over the last 20 days, else SHY on  | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "SPY", "SHY"]
    trade_symbols = ["SPY", "SHY"]
    params = {'leader': 'HYG', 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['crash_vol', 'market_trend']
