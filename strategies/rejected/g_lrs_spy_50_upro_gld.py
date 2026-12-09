"""Backlog idea #10436 (sma_switch). Generated from research/backlog.jsonl.

Hold UPRO while SPY closes above its 50-day average, else GLD (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10436
    family = "sma_switch"
    description = "Hold UPRO while SPY closes above its 50-day average, else GLD (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "UPRO", "GLD"]
    trade_symbols = ["UPRO", "GLD"]
    params = {'on': 'SPY', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}
    overlays = []
