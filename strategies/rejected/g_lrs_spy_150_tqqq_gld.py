"""Backlog idea #10520 (sma_switch). Generated from research/backlog.jsonl.

Hold TQQQ while SPY closes above its 150-day average, else GLD (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10520
    family = "sma_switch"
    description = "Hold TQQQ while SPY closes above its 150-day average, else GLD (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'on': 'SPY', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = []
