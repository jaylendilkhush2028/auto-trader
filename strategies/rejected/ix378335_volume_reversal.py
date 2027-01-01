"""Backlog idea #378335 (volume_reversal). Generated from research/backlog.jsonl.

Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: move 0.01 -> 0.008.
Why it might work: high-volume moves are mostly liquidity trades that market makers are paid to absorb, so they reverse; low-volume moves carry information and continue, so the same drop means opposite things.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378335
    family = "volume_reversal"
    description = "Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: move 0.01 -> 0.008."
    source = "Campbell, Grossman & Wang, 'Trading volume and serial correlation in stock returns' (QJE 1993); Llorente, Michaely, Saar & Wang (RFS 2002) https://doi.org/10.2307/2118454"
    symbols = ["QQQ", "IEF", "SHY", "QLD"]
    trade_symbols = ["QLD", "SHY"]
    params = {'gauge': 'QQQ', 'risk_on': 'QLD', 'risk_off': 'SHY', 'k': 1, 'vol_n': 100, 'hi': 2.0, 'lo': 0.56, 'move': 0.008, 'mode': 'filter', 'hold': 2, 'trend': 50, 'freq': 'W'}
    overlays = []
