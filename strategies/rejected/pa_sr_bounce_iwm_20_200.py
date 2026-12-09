"""Backlog idea #12678 (sr_bounce). Generated from research/backlog.jsonl.

[1 Support/resistance] Buy a rejection bar at the n-bar low (support), stop below it, target the n-bar high. On IWM (daily), settings {'n': 20, 'trend': 200}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12678
    family = "sr_bounce"
    description = "[1 Support/resistance] Buy a rejection bar at the n-bar low (support), stop below it, target the n-bar high. On IWM (daily), settings {'n': 20, 'trend': 200}."
    source = "Osler, 'Support for Resistance: Technical Analysis and Intraday Exchange Rates', FRBNY EPR 2000 https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf"
    symbols = ["IWM"]
    trade_symbols = []
    params = {'n': 20, 'trend': 200}
    overlays = []
