"""Backlog idea #14490 (intraday_noise_area, 30m bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. GLD on 30m bars, settings {'lookback': 28, 'band_mult': 1.5} | variation: band_mult 1.5 -> 2.25; GLD -> UPRO; lookback 28 -> 35.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14490
    rule = 'noise_area'
    symbols = ['UPRO']
    timeframe = '30m'
    flat_overnight = True
    params = {'lookback': 35, 'band_mult': 2.25}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. GLD on 30m bars, settings {'lookback': 28, 'band_mult': 1.5} | variation: band_mult 1.5 -> 2.25; GLD -> UPRO; lookback 28 -> 35."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
