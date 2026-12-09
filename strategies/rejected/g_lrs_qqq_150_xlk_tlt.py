"""Backlog idea #10190 (sma_switch). Generated from research/backlog.jsonl.

Hold XLK while QQQ closes above its 150-day average, else TLT (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10190
    family = "sma_switch"
    description = "Hold XLK while QQQ closes above its 150-day average, else TLT (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "XLK", "TLT"]
    trade_symbols = ["XLK", "TLT"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['XLK'], 'risk_off': ['TLT']}
    overlays = []
