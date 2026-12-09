"""Backlog idea #10068 (sma_switch). Generated from research/backlog.jsonl.

Hold QQQ while QQQ closes above its 100-day average, else IEF (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10068
    family = "sma_switch"
    description = "Hold QQQ while QQQ closes above its 100-day average, else IEF (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "IEF"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'on': 'QQQ', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = []
