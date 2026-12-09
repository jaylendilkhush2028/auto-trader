"""Backlog idea #31290 (intraday_noise_area, 15m bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 15m bars, settings {'lookback': 7, 'band_mult': 1.0} | variation: band_mult 1.0 -> 0.8; lookback 10 -> 15; band_mult 0.8 -> 1.6.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 31290
    rule = 'noise_area'
    symbols = ['TQQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'lookback': 15, 'band_mult': 1.6}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 15m bars, settings {'lookback': 7, 'band_mult': 1.0} | variation: band_mult 1.0 -> 0.8; lookback 10 -> 15; band_mult 0.8 -> 1.6."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
