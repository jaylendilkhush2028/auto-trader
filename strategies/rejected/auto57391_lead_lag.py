"""Backlog idea #57391 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else SHY | variation: SHY -> GLD.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57391
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else SHY | variation: SHY -> GLD."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "XLK", "SHY", "SPY", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'leader': 'HYG', 'n': 62, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['market_trend']
