"""Backlog idea #10048 (sma_switch). Generated from research/backlog.jsonl.

Hold SPY while QQQ closes above its 100-day average, else GLD (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10048
    family = "sma_switch"
    description = "Hold SPY while QQQ closes above its 100-day average, else GLD (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "SPY", "GLD"]
    trade_symbols = ["SPY", "GLD"]
    params = {'on': 'QQQ', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['GLD']}
    overlays = []
