"""Backlog idea #10354 (sma_switch). Generated from research/backlog.jsonl.

Hold QLD while QQQ closes above its 250-day average, else TLT (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10354
    family = "sma_switch"
    description = "Hold QLD while QQQ closes above its 250-day average, else TLT (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "QLD", "TLT"]
    trade_symbols = ["QLD", "TLT"]
    params = {'on': 'QQQ', 'n': 250, 'risk_on': ['QLD'], 'risk_off': ['TLT']}
    overlays = []
