"""Backlog idea #40707 (intraday_noise_area, 15m bars). Generated from research/backlog.jsonl.

Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 5m bars, settings {'lookback': 14, 'band_mult': 1.5} | variation: DIA -> QQQ.
Why it might work: moves beyond the usual intraday noise band signal real demand that tends to continue into the close.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 40707
    rule = 'noise_area'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'lookback': 15, 'band_mult': 1.05}
    description = "Noise-area breakout: long above / short below the average move from the open at that time of day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close. TQQQ on 5m bars, settings {'lookback': 14, 'band_mult': 1.5} | variation: DIA -> QQQ."
    source = "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', SFI RP 24-97 (2024) https://ideas.repec.org/p/chf/rpseri/rp2497.html"
