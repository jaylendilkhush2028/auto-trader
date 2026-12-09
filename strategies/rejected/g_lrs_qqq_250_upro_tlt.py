"""Backlog idea #10434 (sma_switch). Generated from research/backlog.jsonl.

Hold UPRO while QQQ closes above its 250-day average, else TLT (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10434
    family = "sma_switch"
    description = "Hold UPRO while QQQ closes above its 250-day average, else TLT (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "UPRO", "TLT"]
    trade_symbols = ["UPRO", "TLT"]
    params = {'on': 'QQQ', 'n': 250, 'risk_on': ['UPRO'], 'risk_off': ['TLT']}
    overlays = []
