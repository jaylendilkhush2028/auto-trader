"""Backlog idea #10098 (sma_switch). Generated from research/backlog.jsonl.

Hold QQQ while SPY closes above its 100-day average, else TLT (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10098
    family = "sma_switch"
    description = "Hold QQQ while SPY closes above its 100-day average, else TLT (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "QQQ", "TLT"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'on': 'SPY', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}
    overlays = []
