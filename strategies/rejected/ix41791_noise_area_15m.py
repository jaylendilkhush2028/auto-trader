"""Backlog idea #41791 (intraday_noise_area, 15m bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. IWM on 1m bars, settings {'lookback': 28, 'band_mult': 1.5} | slight adjustment: market IWM -> QLD; 1m -> 15m bars.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 41791
    rule = 'noise_area'
    symbols = ['QLD']
    timeframe = '15m'
    flat_overnight = True
    params = {'lookback': 28, 'band_mult': 1.5}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. IWM on 1m bars, settings {'lookback': 28, 'band_mult': 1.5} | slight adjustment: market IWM -> QLD; 1m -> 15m bars."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
