"""Backlog idea #9866 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else IEF | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9866
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else IEF | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility)."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "XLK", "IEF", "SPY"]
    trade_symbols = ["XLK", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['crash_vol', 'vol_target']
