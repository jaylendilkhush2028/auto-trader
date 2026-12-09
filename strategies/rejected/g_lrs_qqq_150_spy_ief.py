"""Backlog idea #9990 (sma_switch). Generated from research/backlog.jsonl.

Hold SPY while QQQ closes above its 150-day average, else IEF (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9990
    family = "sma_switch"
    description = "Hold SPY while QQQ closes above its 150-day average, else IEF (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['SPY'], 'risk_off': ['IEF']}
    overlays = []
