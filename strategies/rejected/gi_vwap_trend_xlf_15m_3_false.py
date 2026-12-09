"""Backlog idea #11372 (intraday_vwap_trend, 15m bars). Generated from research/backlog.jsonl.

VWAP trend: long above session VWAP, short below, flat at the close. XLF on 15m bars, settings {'skip_first_bars': 3, 'long_only': False}.
Why it might work: large orders benchmarked to VWAP keep pushing price in the direction of its deviation from VWAP.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 11372
    rule = 'vwap_trend'
    symbols = ['XLF']
    timeframe = '15m'
    flat_overnight = True
    params = {'skip_first_bars': 3, 'long_only': False}
    description = "VWAP trend: long above session VWAP, short below, flat at the close. XLF on 15m bars, settings {'skip_first_bars': 3, 'long_only': False}."
    source = "Zarattini & Aziz, 'Volume Weighted Average Price (VWAP): The Holy Grail for Day Trading Systems', SSRN 2023 https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/"
