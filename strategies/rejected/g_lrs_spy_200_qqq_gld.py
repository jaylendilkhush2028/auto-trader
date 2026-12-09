"""Backlog idea #10122 (sma_switch). Generated from research/backlog.jsonl.

Hold QQQ while SPY closes above its 200-day average, else GLD (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10122
    family = "sma_switch"
    description = "Hold QQQ while SPY closes above its 200-day average, else GLD (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'on': 'SPY', 'n': 200, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = []
