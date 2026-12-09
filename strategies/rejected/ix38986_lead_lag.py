"""Backlog idea #38986 (lead_lag). Generated from research/backlog.jsonl.

Hold TQQQ when emerging markets rose over the last 63 days, else IEF | slight adjustment: n 63 -> 38; + atr filter exit.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38986
    family = "lead_lag"
    description = "Hold TQQQ when emerging markets rose over the last 63 days, else IEF | slight adjustment: n 63 -> 38; + atr filter exit."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["EEM", "TQQQ", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'EEM', 'n': 38, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['atr_filter']
