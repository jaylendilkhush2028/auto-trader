"""Backlog idea #13174 (intraday_pdhl, 15m bars). Generated from research/backlog.jsonl.

Previous day high/low: trade breakouts of (or sweeps and reclaims around) yesterday's extremes, flat at the close. IWM on 15m bars, settings as published.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13174
    rule = 'pdhl'
    symbols = ['IWM']
    timeframe = '15m'
    flat_overnight = True
    params = {}
    description = "Previous day high/low: trade breakouts of (or sweeps and reclaims around) yesterday's extremes, flat at the close. IWM on 15m bars, settings as published."
    source = "Osler, 'Support for Resistance: Technical Analysis and Intraday Exchange Rates', FRBNY Economic Policy Review 2000 (orders cluster at prior highs/lows) https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf"
