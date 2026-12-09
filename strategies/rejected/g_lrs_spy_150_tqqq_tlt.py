"""Backlog idea #10500 (sma_switch). Generated from research/backlog.jsonl.

Hold TQQQ while SPY closes above its 150-day average, else TLT (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10500
    family = "sma_switch"
    description = "Hold TQQQ while SPY closes above its 150-day average, else TLT (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'on': 'SPY', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}
    overlays = []
