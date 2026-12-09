"""Backlog idea #44684 (intraday_vwap_bands, 5m bars). Generated from research/backlog.jsonl.

VWAP standard-deviation bands: revert from 2-sd extremes back to VWAP, or ride closes beyond the bands while price holds VWAP; flat at the close. QQQ on 5m bars, settings {'k': 2.5, 'skip_first_bars': 6} | sprint 4 (mean_reversion) variation: XLK -> IWM; IWM -> GLD.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 44684
    rule = 'vwap_bands'
    symbols = ['GLD']
    timeframe = '5m'
    flat_overnight = True
    params = {'k': 5.0, 'skip_first_bars': 9}
    description = "VWAP standard-deviation bands: revert from 2-sd extremes back to VWAP, or ride closes beyond the bands while price holds VWAP; flat at the close. QQQ on 5m bars, settings {'k': 2.5, 'skip_first_bars': 6} | sprint 4 (mean_reversion) variation: XLK -> IWM; IWM -> GLD."
    source = "Berkowitz, Logue & Noser, 'The Total Cost of Transactions on the NYSE' (J. Finance 1988, VWAP benchmark); Zarattini & Aziz (2023) VWAP trend https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/"
