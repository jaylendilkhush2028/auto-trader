"""Backlog idea #39926 (intraday_noise_area, 30m bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 30m bars, settings {'lookback': 7, 'band_mult': 1.0} | variation: band_mult 0.588 -> 0.882; lookback 4 -> 3; band_mult 0.882 -> 1.764.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39926
    rule = 'noise_area'
    symbols = ['TQQQ']
    timeframe = '30m'
    flat_overnight = True
    params = {'lookback': 3, 'band_mult': 1.764}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 30m bars, settings {'lookback': 7, 'band_mult': 1.0} | variation: band_mult 0.588 -> 0.882; lookback 4 -> 3; band_mult 0.882 -> 1.764."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
