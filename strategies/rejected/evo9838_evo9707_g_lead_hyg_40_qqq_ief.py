"""Backlog idea #9838 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else IEF | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9838
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else IEF | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility)."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "QQQ", "IEF", "SPY"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['crash_vol', 'vol_target']
