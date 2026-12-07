"""Backlog idea #1003 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold QQQ, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1003
    family = "ratio_regime"
    description = "Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold QQQ, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "SPY"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = ['crash_vol', 'vol_target', 'market_trend']
