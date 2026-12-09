"""Backlog idea #12705 (breakout_retest). Generated from research/backlog.jsonl.

[3 Retest] After a break of the n-bar high, buy the first pullback that holds the broken level. On SPY (daily), settings {'n': 55, 'within': 15}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12705
    family = "breakout_retest"
    description = "[3 Retest] After a break of the n-bar high, buy the first pullback that holds the broken level. On SPY (daily), settings {'n': 55, 'within': 15}."
    source = "Osler (FRBNY 2000): broken resistance becomes support; Bulkowski, 'Encyclopedia of Chart Patterns' (throwbacks) https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'n': 55, 'within': 15}
    overlays = []
