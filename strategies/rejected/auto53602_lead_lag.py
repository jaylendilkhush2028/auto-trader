"""Backlog idea #53602 (lead_lag). Generated from research/backlog.jsonl.

Hold TQQQ when high-yield credit rose over the last 20 days, else IEF | variation: SHY -> GLD; n 20 -> 14.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53602
    family = "lead_lag"
    description = "Hold TQQQ when high-yield credit rose over the last 20 days, else IEF | variation: SHY -> GLD; n 20 -> 14."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "TQQQ", "IEF", "SHY", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'leader': 'HYG', 'n': 14, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}
    overlays = []
