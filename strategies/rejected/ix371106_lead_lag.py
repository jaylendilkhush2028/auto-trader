"""Backlog idea #371106 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else SHY | slight adjustment: n 35 -> 56.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371106
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else SHY | slight adjustment: n 35 -> 56."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "XLK", "GLD"]
    trade_symbols = ["XLK", "GLD"]
    params = {'leader': 'HYG', 'n': 56, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['market_trend']
