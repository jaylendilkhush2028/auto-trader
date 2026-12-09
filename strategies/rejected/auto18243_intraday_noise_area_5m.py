"""Backlog idea #18243 (intraday_noise_area, 5m bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. QQQ on 5m bars, settings {'lookback': 28, 'band_mult': 1.5} | variation: lookback 28 -> 56; lookback 56 -> 84; lookback 84 -> 168.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 18243
    rule = 'noise_area'
    symbols = ['QQQ']
    timeframe = '5m'
    flat_overnight = True
    params = {'lookback': 168, 'band_mult': 1.5}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. QQQ on 5m bars, settings {'lookback': 28, 'band_mult': 1.5} | variation: lookback 28 -> 56; lookback 56 -> 84; lookback 84 -> 168."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
