"""Backlog idea #891 (blend). Generated from research/backlog.jsonl.

Hold SPY when high-yield credit rose over the last 20 days, else SHY on  | mutation: blend with ibs_sectors_vt (equal weight).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 891
    family = "blend"
    description = "Hold SPY when high-yield credit rose over the last 20 days, else SHY on  | mutation: blend with ibs_sectors_vt (equal weight)."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "SPY", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["SPY", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
