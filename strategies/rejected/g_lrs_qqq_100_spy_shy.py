"""Backlog idea #10008 (sma_switch). Generated from research/backlog.jsonl.

Hold SPY while QQQ closes above its 100-day average, else SHY (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10008
    family = "sma_switch"
    description = "Hold SPY while QQQ closes above its 100-day average, else SHY (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "SPY", "SHY"]
    trade_symbols = ["SPY", "SHY"]
    params = {'on': 'QQQ', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['SHY']}
    overlays = []
