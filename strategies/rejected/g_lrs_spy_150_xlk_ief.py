"""Backlog idea #10140 (sma_switch). Generated from research/backlog.jsonl.

Hold XLK while SPY closes above its 150-day average, else IEF (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10140
    family = "sma_switch"
    description = "Hold XLK while SPY closes above its 150-day average, else IEF (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "XLK", "IEF"]
    trade_symbols = ["XLK", "IEF"]
    params = {'on': 'SPY', 'n': 150, 'risk_on': ['XLK'], 'risk_off': ['IEF']}
    overlays = []
