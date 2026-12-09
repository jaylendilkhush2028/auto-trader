"""Backlog idea #8413 (cross_asset_tsmom). Generated from research/backlog.jsonl.

Hold QLD while both stocks and TLT beat cash over 252 days; TLT when only bonds do; else SHY (monthly)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8413
    family = "cross_asset_tsmom"
    description = "Hold QLD while both stocks and TLT beat cash over 252 days; TLT when only bonds do; else SHY (monthly)"
    source = "Pitkajarvi, Suominen & Vaittinen, 'Cross-asset signals and time series momentum' (JFE 2020) https://research.vu.nl/en/publications/cross-asset-signals-and-time-series-momentum/"
    symbols = ["QLD", "TLT", "SHY"]
    trade_symbols = []
    params = {'equities': ['QLD'], 'bond': 'TLT', 'cash': 'SHY', 'n': 252, 'freq': 'M'}
    overlays = []
