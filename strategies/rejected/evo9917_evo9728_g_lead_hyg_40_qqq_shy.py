"""Backlog idea #9917 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else SHY | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9917
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else SHY | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets)."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "QQQ", "SHY", "SPY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['market_trend', 'crash_vol']
