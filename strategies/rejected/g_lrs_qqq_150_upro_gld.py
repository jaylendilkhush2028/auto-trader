"""Backlog idea #10450 (sma_switch). Generated from research/backlog.jsonl.

Hold UPRO while QQQ closes above its 150-day average, else GLD (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10450
    family = "sma_switch"
    description = "Hold UPRO while QQQ closes above its 150-day average, else GLD (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "UPRO", "GLD"]
    trade_symbols = ["UPRO", "GLD"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}
    overlays = []
