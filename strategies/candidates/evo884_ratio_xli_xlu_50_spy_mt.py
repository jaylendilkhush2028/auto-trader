"""Backlog idea #884 (blend). Generated from research/backlog.jsonl.

Risk-on when industrials/utilities (XLI/XLU) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on  | mutation: blend with ibs_sectors_vt (equal weight).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 884
    family = "blend"
    description = "Risk-on when industrials/utilities (XLI/XLU) is above its 50-day: hold SPY (only above its 200-day), else IEF (only while SPY is above its 200-day) on  | mutation: blend with ibs_sectors_vt (equal weight)."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLI", "XLU", "SPY", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB"]
    trade_symbols = ["SPY", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': ['market_trend'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
