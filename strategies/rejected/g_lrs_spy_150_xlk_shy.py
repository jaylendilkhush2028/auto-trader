"""Backlog idea #10160 (sma_switch). Generated from research/backlog.jsonl.

Hold XLK while SPY closes above its 150-day average, else SHY (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10160
    family = "sma_switch"
    description = "Hold XLK while SPY closes above its 150-day average, else SHY (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "XLK", "SHY"]
    trade_symbols = ["XLK", "SHY"]
    params = {'on': 'SPY', 'n': 150, 'risk_on': ['XLK'], 'risk_off': ['SHY']}
    overlays = []
