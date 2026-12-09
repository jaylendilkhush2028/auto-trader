"""Backlog idea #15034 (intraday_noise_area, 1h bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. UPRO on 1h bars, settings {'lookback': 28, 'band_mult': 1.0} | variation: band_mult 1.0 -> 2.0; band_mult 2.0 -> 3.0; lookback 28 -> 56.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 15034
    rule = 'noise_area'
    symbols = ['UPRO']
    timeframe = '1h'
    flat_overnight = True
    params = {'lookback': 56, 'band_mult': 3.0}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. UPRO on 1h bars, settings {'lookback': 28, 'band_mult': 1.0} | variation: band_mult 1.0 -> 2.0; band_mult 2.0 -> 3.0; lookback 28 -> 56."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
