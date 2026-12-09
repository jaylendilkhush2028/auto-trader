"""Backlog idea #10414 (sma_switch). Generated from research/backlog.jsonl.

Hold UPRO while QQQ closes above its 250-day average, else SHY (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10414
    family = "sma_switch"
    description = "Hold UPRO while QQQ closes above its 250-day average, else SHY (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "UPRO", "SHY"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'on': 'QQQ', 'n': 250, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}
    overlays = []
