"""Backlog idea #73870 (volume_reversal). Generated from research/backlog.jsonl.

Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | sprint 7 (volume_return_dynamics) variation: SPY -> TQQQ; TLT -> IEF.
Why it might work: high-volume moves are mostly liquidity trades that market makers are paid to absorb, so they reverse; low-volume moves carry information and continue, so the same drop means opposite things.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 73870
    family = "volume_reversal"
    description = "Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | sprint 7 (volume_return_dynamics) variation: SPY -> TQQQ; TLT -> IEF."
    source = "Campbell, Grossman & Wang, 'Trading volume and serial correlation in stock returns' (QJE 1993); Llorente, Michaely, Saar & Wang (RFS 2002) https://doi.org/10.2307/2118454"
    symbols = ["QQQ", "SPY", "TLT", "TQQQ", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'k': 1, 'vol_n': 50, 'hi': 1.75, 'lo': 0.7, 'move': 0.02, 'mode': 'filter', 'hold': 1, 'trend': 100, 'freq': 'D'}
    overlays = []
