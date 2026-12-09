"""Backlog idea #17445 (intraday_noise_area, 30m bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 30m bars, settings {'lookback': 14, 'band_mult': 1.5} | variation: band_mult 1.05 -> 0.735; band_mult 0.735 -> 0.3675; band_mult 0.3675 -> 0.735.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17445
    rule = 'noise_area'
    symbols = ['TQQQ']
    timeframe = '30m'
    flat_overnight = True
    params = {'lookback': 14, 'band_mult': 0.735}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 30m bars, settings {'lookback': 14, 'band_mult': 1.5} | variation: band_mult 1.05 -> 0.735; band_mult 0.735 -> 0.3675; band_mult 0.3675 -> 0.735."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
