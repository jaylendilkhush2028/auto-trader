"""Backlog idea #1843 (cross_asset_tsmom). Generated from research/backlog.jsonl.

Cross-asset time-series momentum on SPY/EFA/EEM and IEF (12-month signals), weekly rebalancing on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1843
    family = "cross_asset_tsmom"
    description = "Cross-asset time-series momentum on SPY/EFA/EEM and IEF (12-month signals), weekly rebalancing on ."
    source = "Pitkajarvi, Suominen & Vaittinen, 'Cross-asset signals and time series momentum' (JFE 2020) https://research.vu.nl/en/publications/cross-asset-signals-and-time-series-momentum/"
    symbols = ["SPY", "EFA", "EEM", "IEF", "SHY"]
    trade_symbols = []
    params = {'equities': ['SPY', 'EFA', 'EEM'], 'bond': 'IEF', 'cash': 'SHY', 'n': 252, 'freq': 'W'}
    overlays = []
