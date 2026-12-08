"""Backlog idea #1553 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the EM/US (EEM/SPY) ratio is above its 50-day average: hold QQQ, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1553
    family = "ratio_regime"
    description = "Risk-on when the EM/US (EEM/SPY) ratio is above its 50-day average: hold QQQ, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["EEM", "SPY", "QQQ", "IEF"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'num': 'EEM', 'den': 'SPY', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = ['crash_vol', ['vol_target', {'target': 0.07}]]
