"""Backlog idea #22661 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when IG credit rose over the last 126 days, else SHY | sprint 1 (pairs_stat_arb) variation: add overlay crash_vol.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 22661
    family = "lead_lag"
    description = "Hold QQQ when IG credit rose over the last 126 days, else SHY | sprint 1 (pairs_stat_arb) variation: add overlay crash_vol."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["LQD", "QQQ", "SHY", "SPY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'leader': 'LQD', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['crash_vol']
