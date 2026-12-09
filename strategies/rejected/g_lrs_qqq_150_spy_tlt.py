"""Backlog idea #10030 (sma_switch). Generated from research/backlog.jsonl.

Hold SPY while QQQ closes above its 150-day average, else TLT (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10030
    family = "sma_switch"
    description = "Hold SPY while QQQ closes above its 150-day average, else TLT (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "SPY", "TLT"]
    trade_symbols = ["SPY", "TLT"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['SPY'], 'risk_off': ['TLT']}
    overlays = []
