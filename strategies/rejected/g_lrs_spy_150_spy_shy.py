"""Backlog idea #10000 (sma_switch). Generated from research/backlog.jsonl.

Hold SPY while SPY closes above its 150-day average, else SHY (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10000
    family = "sma_switch"
    description = "Hold SPY while SPY closes above its 150-day average, else SHY (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "SHY"]
    trade_symbols = ["SPY", "SHY"]
    params = {'on': 'SPY', 'n': 150, 'risk_on': ['SPY'], 'risk_off': ['SHY']}
    overlays = []
