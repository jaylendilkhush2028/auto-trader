"""Backlog idea #1788 (cross_asset_tsmom). Generated from research/backlog.jsonl.

Hold SPY/QQQ/IWM only while both stocks and TLT beat cash over 252 days; hold TLT when bonds are up and stocks down; else SHY (monthly) on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1788
    family = "cross_asset_tsmom"
    description = "Hold SPY/QQQ/IWM only while both stocks and TLT beat cash over 252 days; hold TLT when bonds are up and stocks down; else SHY (monthly) on ."
    source = "Pitkajarvi, Suominen & Vaittinen, 'Cross-asset signals and time series momentum' (JFE 2020) https://research.vu.nl/en/publications/cross-asset-signals-and-time-series-momentum/"
    symbols = ["SPY", "QQQ", "IWM", "TLT", "SHY"]
    trade_symbols = []
    params = {'equities': ['SPY', 'QQQ', 'IWM'], 'bond': 'TLT', 'cash': 'SHY', 'n': 252}
    overlays = []
