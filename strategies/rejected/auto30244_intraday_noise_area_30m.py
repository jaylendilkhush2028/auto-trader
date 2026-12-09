"""Backlog idea #30244 (intraday_noise_area, 30m bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. SPY on 1h bars, settings {'lookback': 28, 'band_mult': 1.5} | variation: band_mult 1.5 -> 1.875; SPY -> TQQQ; 1h -> 30m bars.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 30244
    rule = 'noise_area'
    symbols = ['TQQQ']
    timeframe = '30m'
    flat_overnight = True
    params = {'lookback': 42, 'band_mult': 1.875}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. SPY on 1h bars, settings {'lookback': 28, 'band_mult': 1.5} | variation: band_mult 1.5 -> 1.875; SPY -> TQQQ; 1h -> 30m bars."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
