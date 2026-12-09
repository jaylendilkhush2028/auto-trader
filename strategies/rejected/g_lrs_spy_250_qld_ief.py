"""Backlog idea #10304 (sma_switch). Generated from research/backlog.jsonl.

Hold QLD while SPY closes above its 250-day average, else IEF (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10304
    family = "sma_switch"
    description = "Hold QLD while SPY closes above its 250-day average, else IEF (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "QLD", "IEF"]
    trade_symbols = ["QLD", "IEF"]
    params = {'on': 'SPY', 'n': 250, 'risk_on': ['QLD'], 'risk_off': ['IEF']}
    overlays = []
