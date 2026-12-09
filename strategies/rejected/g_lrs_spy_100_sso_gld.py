"""Backlog idea #10278 (sma_switch). Generated from research/backlog.jsonl.

Hold SSO while SPY closes above its 100-day average, else GLD (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10278
    family = "sma_switch"
    description = "Hold SSO while SPY closes above its 100-day average, else GLD (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "SSO", "GLD"]
    trade_symbols = ["SSO", "GLD"]
    params = {'on': 'SPY', 'n': 100, 'risk_on': ['SSO'], 'risk_off': ['GLD']}
    overlays = []
