"""Backlog idea #10464 (sma_switch). Generated from research/backlog.jsonl.

Hold TQQQ while SPY closes above its 250-day average, else IEF (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10464
    family = "sma_switch"
    description = "Hold TQQQ while SPY closes above its 250-day average, else IEF (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "TQQQ", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'on': 'SPY', 'n': 250, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}
    overlays = []
