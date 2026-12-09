"""Backlog idea #7009 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when long Treasuries (inverted) fell over the last 126 days, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7009
    family = "lead_lag"
    description = "Hold SPY when long Treasuries (inverted) fell over the last 126 days, else SHY"
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["TLT", "SPY", "SHY"]
    trade_symbols = ["SPY", "SHY"]
    params = {'leader': 'TLT', 'n': 126, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'invert': True}
    overlays = []
