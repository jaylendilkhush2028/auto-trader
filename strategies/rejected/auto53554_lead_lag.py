"""Backlog idea #53554 (lead_lag). Generated from research/backlog.jsonl.

Hold TQQQ when IG credit rose over the last 63 days, else IEF | variation: TQQQ -> QLD; n 63 -> 94.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53554
    family = "lead_lag"
    description = "Hold TQQQ when IG credit rose over the last 63 days, else IEF | variation: TQQQ -> QLD; n 63 -> 94."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["LQD", "TQQQ", "IEF", "QLD"]
    trade_symbols = ["QLD", "IEF"]
    params = {'leader': 'LQD', 'n': 94, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}
    overlays = []
