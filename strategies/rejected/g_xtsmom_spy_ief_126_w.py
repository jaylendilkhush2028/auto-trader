"""Backlog idea #2160 (cross_asset_tsmom). Generated from research/backlog.jsonl.

Hold SPY while both stocks and IEF beat cash over 126 days; IEF when only bonds do; else SHY (weekly)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2160
    family = "cross_asset_tsmom"
    description = "Hold SPY while both stocks and IEF beat cash over 126 days; IEF when only bonds do; else SHY (weekly)"
    source = "Pitkajarvi, Suominen & Vaittinen, 'Cross-asset signals and time series momentum' (JFE 2020) https://research.vu.nl/en/publications/cross-asset-signals-and-time-series-momentum/"
    symbols = ["SPY", "IEF", "SHY"]
    trade_symbols = []
    params = {'equities': ['SPY'], 'bond': 'IEF', 'cash': 'SHY', 'n': 126, 'freq': 'W'}
    overlays = []
