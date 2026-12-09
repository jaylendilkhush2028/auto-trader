"""Backlog idea #39957 (intraday_noise_area, 30m bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 1h bars, settings {'lookback': 28, 'band_mult': 1.0} | variation: lookback 42 -> 52; band_mult 1.2 -> 1.8; band_mult 1.8 -> 1.44.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39957
    rule = 'noise_area'
    symbols = ['TQQQ']
    timeframe = '30m'
    flat_overnight = True
    params = {'lookback': 52, 'band_mult': 1.44}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 1h bars, settings {'lookback': 28, 'band_mult': 1.0} | variation: lookback 42 -> 52; band_mult 1.2 -> 1.8; band_mult 1.8 -> 1.44."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
