"""Backlog idea #10178 (sma_switch). Generated from research/backlog.jsonl.

Hold XLK while SPY closes above its 100-day average, else TLT (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10178
    family = "sma_switch"
    description = "Hold XLK while SPY closes above its 100-day average, else TLT (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "XLK", "TLT"]
    trade_symbols = ["XLK", "TLT"]
    params = {'on': 'SPY', 'n': 100, 'risk_on': ['XLK'], 'risk_off': ['TLT']}
    overlays = []
