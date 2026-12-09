"""Backlog idea #2034 (cross_asset_tsmom). Generated from research/backlog.jsonl.

Cross-asset time-series momentum on SPY/QQQ/IWM and TLT (12-month signals) (positions sized to 10% target volatility) on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2034
    family = "cross_asset_tsmom"
    description = "Cross-asset time-series momentum on SPY/QQQ/IWM and TLT (12-month signals) (positions sized to 10% target volatility) on ."
    source = "Pitkajarvi, Suominen & Vaittinen, 'Cross-asset signals and time series momentum' (JFE 2020) https://research.vu.nl/en/publications/cross-asset-signals-and-time-series-momentum/"
    symbols = ["SPY", "QQQ", "IWM", "TLT", "SHY"]
    trade_symbols = []
    params = {'equities': ['SPY', 'QQQ', 'IWM'], 'bond': 'TLT', 'cash': 'SHY', 'n': 252}
    overlays = ['vol_target']
