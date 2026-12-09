"""Backlog idea #11984 (intraday_vwap_trend, 30m bars). Generated from research/backlog.jsonl.

VWAP trend: long above session VWAP, short below, flat at the close. UPRO on 30m bars, settings {'skip_first_bars': 1, 'long_only': False}.
Why it might work: large orders benchmarked to VWAP keep pushing price in the direction of its deviation from VWAP.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 11984
    rule = 'vwap_trend'
    symbols = ['UPRO']
    timeframe = '30m'
    flat_overnight = True
    params = {'skip_first_bars': 1, 'long_only': False}
    description = "VWAP trend: long above session VWAP, short below, flat at the close. UPRO on 30m bars, settings {'skip_first_bars': 1, 'long_only': False}."
    source = "Zarattini & Aziz, 'Volume Weighted Average Price (VWAP): The Holy Grail for Day Trading Systems', SSRN 2023 https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/"
