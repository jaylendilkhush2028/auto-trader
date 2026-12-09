"""Backlog idea #3058 (cross_asset_tsmom). Generated from research/backlog.jsonl.

Hold QQQ while both stocks and TLT beat cash over 189 days; TLT when only bonds do; else SHY (monthly)
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3058
    family = "cross_asset_tsmom"
    description = "Hold QQQ while both stocks and TLT beat cash over 189 days; TLT when only bonds do; else SHY (monthly)"
    source = "Pitkajarvi, Suominen & Vaittinen, 'Cross-asset signals and time series momentum' (JFE 2020) https://research.vu.nl/en/publications/cross-asset-signals-and-time-series-momentum/"
    symbols = ["QQQ", "TLT", "SHY"]
    trade_symbols = []
    params = {'equities': ['QQQ'], 'bond': 'TLT', 'cash': 'SHY', 'n': 189, 'freq': 'M'}
    overlays = []
