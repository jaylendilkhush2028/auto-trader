"""Backlog idea #3194 (cross_asset_tsmom). Generated from research/backlog.jsonl.

Hold XLK while both stocks and IEF beat cash over 63 days; IEF when only bonds do; else SHY (monthly)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3194
    family = "cross_asset_tsmom"
    description = "Hold XLK while both stocks and IEF beat cash over 63 days; IEF when only bonds do; else SHY (monthly)"
    source = "Pitkajarvi, Suominen & Vaittinen, 'Cross-asset signals and time series momentum' (JFE 2020) https://research.vu.nl/en/publications/cross-asset-signals-and-time-series-momentum/"
    symbols = ["XLK", "IEF", "SHY"]
    trade_symbols = []
    params = {'equities': ['XLK'], 'bond': 'IEF', 'cash': 'SHY', 'n': 63, 'freq': 'M'}
    overlays = []
