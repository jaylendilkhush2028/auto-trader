"""Backlog idea #17762 (intraday_noise_area, 15m bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 15m bars, settings {'lookback': 7, 'band_mult': 1.0} | variation: lookback 7 -> 10; 15m -> 5m bars; 5m -> 15m bars.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17762
    rule = 'noise_area'
    symbols = ['TQQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'lookback': 10, 'band_mult': 1.0}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 15m bars, settings {'lookback': 7, 'band_mult': 1.0} | variation: lookback 7 -> 10; 15m -> 5m bars; 5m -> 15m bars."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
