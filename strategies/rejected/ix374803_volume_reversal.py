"""Backlog idea #374803 (volume_reversal). Generated from research/backlog.jsonl.

Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: move 0.01 -> 0.008.
Why it might work: high-volume moves are mostly liquidity trades that market makers are paid to absorb, so they reverse; low-volume moves carry information and continue, so the same drop means opposite things.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374803
    family = "volume_reversal"
    description = "Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: move 0.01 -> 0.008."
    source = "Campbell, Grossman & Wang, 'Trading volume and serial correlation in stock returns' (QJE 1993); Llorente, Michaely, Saar & Wang (RFS 2002) https://doi.org/10.2307/2118454"
    symbols = ["SPY", "SMH"]
    trade_symbols = ["SMH"]
    params = {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'cash', 'k': 5, 'vol_n': 200, 'hi': 1.75, 'lo': 0.8, 'move': 0.008, 'mode': 'filter', 'hold': 21, 'trend': 200, 'freq': 'D'}
    overlays = []
