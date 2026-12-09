"""Backlog idea #39837 (intraday_noise_area, 1h bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 1h bars, settings {'lookback': 28, 'band_mult': 1.0} | variation: band_mult 1.0 -> 0.7; lookback 66 -> 46; band_mult 0.7 -> 0.56.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39837
    rule = 'noise_area'
    symbols = ['TQQQ']
    timeframe = '1h'
    flat_overnight = True
    params = {'lookback': 46, 'band_mult': 0.56}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 1h bars, settings {'lookback': 28, 'band_mult': 1.0} | variation: band_mult 1.0 -> 0.7; lookback 66 -> 46; band_mult 0.7 -> 0.56."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
