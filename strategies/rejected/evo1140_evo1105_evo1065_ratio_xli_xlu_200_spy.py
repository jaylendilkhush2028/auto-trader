"""Backlog idea #1140 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 200-day average: hold SPY, else IEF on  | mutation: n 200 -> 100 | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1140
    family = "ratio_regime"
    description = "Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 200-day average: hold SPY, else IEF on  | mutation: n 200 -> 100 | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLI", "XLU", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}
    overlays = [['vol_target', {'target': 0.07}]]
