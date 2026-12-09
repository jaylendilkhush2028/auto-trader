"""Backlog idea #10242 (sma_switch). Generated from research/backlog.jsonl.

Hold SSO while SPY closes above its 200-day average, else SHY (leverage rotation)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 10242
    family = "sma_switch"
    description = "Hold SSO while SPY closes above its 200-day average, else SHY (leverage rotation)"
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["SPY", "SSO", "SHY"]
    trade_symbols = ["SSO", "SHY"]
    params = {'on': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['SHY']}
    overlays = []
