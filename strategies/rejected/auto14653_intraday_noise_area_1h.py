"""Backlog idea #14653 (intraday_noise_area, 1h bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. GLD on 1h bars, settings {'lookback': 7, 'band_mult': 1.5} | variation: lookback 7 -> 5; lookback 5 -> 4; GLD -> SMH.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14653
    rule = 'noise_area'
    symbols = ['SMH']
    timeframe = '1h'
    flat_overnight = True
    params = {'lookback': 4, 'band_mult': 1.5}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. GLD on 1h bars, settings {'lookback': 7, 'band_mult': 1.5} | variation: lookback 7 -> 5; lookback 5 -> 4; GLD -> SMH."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
