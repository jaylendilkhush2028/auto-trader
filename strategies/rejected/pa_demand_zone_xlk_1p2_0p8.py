"""Backlog idea #12741 (demand_zone). Generated from research/backlog.jsonl.

[5 Supply/demand] Quiet base bar + strong move bar marks a zone; buy the first return into a fresh zone. On XLK (daily), settings {'disp': 1.2, 'base': 0.8}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12741
    family = "demand_zone"
    description = "[5 Supply/demand] Quiet base bar + strong move bar marks a zone; buy the first return into a fresh zone. On XLK (daily), settings {'disp': 1.2, 'base': 0.8}."
    source = "Sam Seiden supply/demand method (Online Trading Academy); Osler (2000) order clustering https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'disp': 1.2, 'base': 0.8}
    overlays = []
