"""Backlog idea #14951 (intraday_noise_area, 1h bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 1h bars, settings {'lookback': 14, 'band_mult': 1.5} | variation: 1h -> 30m bars; 30m -> 1h bars; band_mult 1.5 -> 1.2.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14951
    rule = 'noise_area'
    symbols = ['TQQQ']
    timeframe = '1h'
    flat_overnight = True
    params = {'lookback': 14, 'band_mult': 1.2}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 1h bars, settings {'lookback': 14, 'band_mult': 1.5} | variation: 1h -> 30m bars; 30m -> 1h bars; band_mult 1.5 -> 1.2."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
