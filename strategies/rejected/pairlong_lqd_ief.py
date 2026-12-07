"""Backlog idea #593 (pairs_reversion). Generated from research/backlog.jsonl.

Long-only LQD/IEF pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts on .
Why it might work: two closely related ETFs drift apart on temporary flows and then converge.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 593
    family = "pairs_reversion"
    description = "Long-only LQD/IEF pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts on ."
    source = "Gatev, Goetzmann & Rouwenhorst, 'Pairs Trading' (RFS 2006) https://doi.org/10.1093/rfs/hhj020"
    symbols = ["LQD", "IEF"]
    trade_symbols = []
    params = {'a': 'LQD', 'b': 'IEF', 'long_only': True}
    overlays = []
