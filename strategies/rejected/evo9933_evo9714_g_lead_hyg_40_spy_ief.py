"""Backlog idea #9933 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when high-yield credit rose over the last 40 days, else IEF | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9933
    family = "lead_lag"
    description = "Hold SPY when high-yield credit rose over the last 40 days, else IEF | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': False}
    overlays = [['vol_target', {'target': 0.07}]]
