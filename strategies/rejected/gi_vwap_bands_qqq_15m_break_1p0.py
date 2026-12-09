"""Backlog idea #13228 (intraday_vwap_bands, 15m bars). Generated from research/backlog.jsonl.

VWAP standard-deviation bands: revert from 2-sd extremes back to VWAP, or ride closes beyond the bands while price holds VWAP; flat at the close. QQQ on 15m bars, settings {'mode': 'break', 'k': 1.0}.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13228
    rule = 'vwap_bands'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'mode': 'break', 'k': 1.0}
    description = "VWAP standard-deviation bands: revert from 2-sd extremes back to VWAP, or ride closes beyond the bands while price holds VWAP; flat at the close. QQQ on 15m bars, settings {'mode': 'break', 'k': 1.0}."
    source = "Berkowitz, Logue & Noser, 'The Total Cost of Transactions on the NYSE' (J. Finance 1988, VWAP benchmark); Zarattini & Aziz (2023) VWAP trend https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/"
