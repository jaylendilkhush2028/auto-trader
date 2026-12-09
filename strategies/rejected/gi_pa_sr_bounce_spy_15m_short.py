"""Backlog idea #13268 (intraday_pa_sr_bounce, 15m bars). Generated from research/backlog.jsonl.

[1 Support/resistance] Buy a rejection bar at the n-bar low (support), stop below it, target the n-bar high (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13268
    rule = 'pa_sr_bounce'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[1 Support/resistance] Buy a rejection bar at the n-bar low (support), stop below it, target the n-bar high (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "Osler, 'Support for Resistance: Technical Analysis and Intraday Exchange Rates', FRBNY EPR 2000 https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf"
