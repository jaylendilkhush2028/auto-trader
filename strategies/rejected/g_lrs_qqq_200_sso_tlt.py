"""Backlog idea #10272 (sma_switch). Generated from research/backlog.jsonl.

Hold SSO while QQQ closes above its 200-day average, else TLT (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10272
    family = "sma_switch"
    description = "Hold SSO while QQQ closes above its 200-day average, else TLT (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "SSO", "TLT"]
    trade_symbols = ["SSO", "TLT"]
    params = {'on': 'QQQ', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['TLT']}
    overlays = []
