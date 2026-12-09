"""Backlog idea #13215 (intraday_vwap_bands, 5m bars). Generated from research/backlog.jsonl.

VWAP standard-deviation bands: revert from 2-sd extremes back to VWAP, or ride closes beyond the bands while price holds VWAP; flat at the close. SPY on 5m bars, settings as published.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13215
    rule = 'vwap_bands'
    symbols = ['SPY']
    timeframe = '5m'
    flat_overnight = True
    params = {}
    description = 'VWAP standard-deviation bands: revert from 2-sd extremes back to VWAP, or ride closes beyond the bands while price holds VWAP; flat at the close. SPY on 5m bars, settings as published.'
    source = "Berkowitz, Logue & Noser, 'The Total Cost of Transactions on the NYSE' (J. Finance 1988, VWAP benchmark); Zarattini & Aziz (2023) VWAP trend https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/"
