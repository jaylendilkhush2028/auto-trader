"""Backlog idea #373 (pairs_reversion). Generated from research/backlog.jsonl.

Long-only GLD/GDX pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts on .
Why it might work: two closely related ETFs drift apart on temporary flows and then converge.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373
    family = "pairs_reversion"
    description = "Long-only GLD/GDX pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts on ."
    source = "Gatev, Goetzmann & Rouwenhorst, 'Pairs Trading' (RFS 2006) https://doi.org/10.1093/rfs/hhj020"
    symbols = ["GLD", "GDX"]
    trade_symbols = []
    params = {'a': 'GLD', 'b': 'GDX', 'long_only': True}
    overlays = []
