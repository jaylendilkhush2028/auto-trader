"""Backlog idea #1786 (cross_asset_tsmom). Generated from research/backlog.jsonl.

Hold EEM only while both stocks and IEF beat cash over 252 days; hold IEF when bonds are up and stocks down; else SHY (monthly) on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1786
    family = "cross_asset_tsmom"
    description = "Hold EEM only while both stocks and IEF beat cash over 252 days; hold IEF when bonds are up and stocks down; else SHY (monthly) on ."
    source = "Pitkajarvi, Suominen & Vaittinen, 'Cross-asset signals and time series momentum' (JFE 2020) https://research.vu.nl/en/publications/cross-asset-signals-and-time-series-momentum/"
    symbols = ["EEM", "IEF", "SHY"]
    trade_symbols = []
    params = {'equities': ['EEM'], 'bond': 'IEF', 'cash': 'SHY', 'n': 252}
    overlays = []
