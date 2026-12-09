"""Backlog idea #12747 (demand_zone). Generated from research/backlog.jsonl.

[5 Supply/demand] Quiet base bar + strong move bar marks a zone; buy the first return into a fresh zone. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12747
    family = "demand_zone"
    description = "[5 Supply/demand] Quiet base bar + strong move bar marks a zone; buy the first return into a fresh zone. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published."
    source = "Sam Seiden supply/demand method (Online Trading Academy); Osler (2000) order clustering https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {}
    overlays = []
