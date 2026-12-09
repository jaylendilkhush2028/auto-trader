"""Backlog idea #14713 (intraday_vwap_trend, 30m bars). Generated from research/backlog.jsonl.

VWAP trend: long above session VWAP, short below, flat at the close. TLT on 1h bars, settings {'skip_first_bars': 3, 'long_only': True} | variation: 1h -> 30m bars; skip_first_bars 3 -> 6; skip_first_bars 6 -> 12.
Why it might work: large orders benchmarked to VWAP keep pushing price in the direction of its deviation from VWAP.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14713
    rule = 'vwap_trend'
    symbols = ['TLT']
    timeframe = '30m'
    flat_overnight = True
    params = {'skip_first_bars': 12, 'long_only': True}
    description = "VWAP trend: long above session VWAP, short below, flat at the close. TLT on 1h bars, settings {'skip_first_bars': 3, 'long_only': True} | variation: 1h -> 30m bars; skip_first_bars 3 -> 6; skip_first_bars 6 -> 12."
    source = "Zarattini & Aziz, 'Volume Weighted Average Price (VWAP): The Holy Grail for Day Trading Systems', SSRN 2023 https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/"
