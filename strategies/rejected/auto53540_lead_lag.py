"""Backlog idea #53540 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when IG credit rose over the last 126 days, else IEF | variation: n 126 -> 189; n 189 -> 151; add overlay market_trend.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53540
    family = "lead_lag"
    description = "Hold QQQ when IG credit rose over the last 126 days, else IEF | variation: n 126 -> 189; n 189 -> 151; add overlay market_trend."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["LQD", "QQQ", "IEF", "TQQQ", "SPY"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'LQD', 'n': 151, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['market_trend']
