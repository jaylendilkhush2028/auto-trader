"""Backlog idea #376503 (volume_reversal). Generated from research/backlog.jsonl.

Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: hi 1.5 -> 1.2.
Why it might work: high-volume moves are mostly liquidity trades that market makers are paid to absorb, so they reverse; low-volume moves carry information and continue, so the same drop means opposite things.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376503
    family = "volume_reversal"
    description = "Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: hi 1.5 -> 1.2."
    source = "Campbell, Grossman & Wang, 'Trading volume and serial correlation in stock returns' (QJE 1993); Llorente, Michaely, Saar & Wang (RFS 2002) https://doi.org/10.2307/2118454"
    symbols = ["SPY", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'k': 2, 'vol_n': 20, 'hi': 1.2, 'lo': 0.7, 'move': 0.01, 'mode': 'filter', 'hold': 1, 'trend': 200, 'freq': 'W'}
    overlays = []
