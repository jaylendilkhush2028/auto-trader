"""Backlog idea #12745 (demand_zone). Generated from research/backlog.jsonl.

[5 Supply/demand] Quiet base bar + strong move bar marks a zone; buy the first return into a fresh zone. On SMH (daily), settings {'rr': 3.0, 'max_hold': 30}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12745
    family = "demand_zone"
    description = "[5 Supply/demand] Quiet base bar + strong move bar marks a zone; buy the first return into a fresh zone. On SMH (daily), settings {'rr': 3.0, 'max_hold': 30}."
    source = "Sam Seiden supply/demand method (Online Trading Academy); Osler (2000) order clustering https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'rr': 3.0, 'max_hold': 30}
    overlays = []
