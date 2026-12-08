"""Backlog idea #1832 (cross_asset_tsmom). Generated from research/backlog.jsonl.

Hold EFA only while both stocks and IEF beat cash over 126 days; hold IEF when bonds are up and stocks down; else SHY (monthly) on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1832
    family = "cross_asset_tsmom"
    description = "Hold EFA only while both stocks and IEF beat cash over 126 days; hold IEF when bonds are up and stocks down; else SHY (monthly) on ."
    source = "Pitkajarvi, Suominen & Vaittinen, 'Cross-asset signals and time series momentum' (JFE 2020) https://research.vu.nl/en/publications/cross-asset-signals-and-time-series-momentum/"
    symbols = ["EFA", "IEF", "SHY"]
    trade_symbols = []
    params = {'equities': ['EFA'], 'bond': 'IEF', 'cash': 'SHY', 'n': 126}
    overlays = []
