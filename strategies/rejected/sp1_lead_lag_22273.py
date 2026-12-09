"""Backlog idea #22273 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when IG credit rose over the last 126 days, else IEF | sprint 1 (pairs_stat_arb) variation: IEF -> SHY.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 22273
    family = "lead_lag"
    description = "Hold QQQ when IG credit rose over the last 126 days, else IEF | sprint 1 (pairs_stat_arb) variation: IEF -> SHY."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["LQD", "QQQ", "IEF", "SHY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'leader': 'LQD', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = []
