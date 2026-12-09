"""Backlog idea #10152 (sma_switch). Generated from research/backlog.jsonl.

Hold XLK while QQQ closes above its 200-day average, else IEF (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10152
    family = "sma_switch"
    description = "Hold XLK while QQQ closes above its 200-day average, else IEF (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "XLK", "IEF"]
    trade_symbols = ["XLK", "IEF"]
    params = {'on': 'QQQ', 'n': 200, 'risk_on': ['XLK'], 'risk_off': ['IEF']}
    overlays = []
