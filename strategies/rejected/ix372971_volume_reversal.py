"""Backlog idea #372971 (volume_reversal). Generated from research/backlog.jsonl.

Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: + atr filter exit.
Why it might work: high-volume moves are mostly liquidity trades that market makers are paid to absorb, so they reverse; low-volume moves carry information and continue, so the same drop means opposite things.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372971
    family = "volume_reversal"
    description = "Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: + atr filter exit."
    source = "Campbell, Grossman & Wang, 'Trading volume and serial correlation in stock returns' (QJE 1993); Llorente, Michaely, Saar & Wang (RFS 2002) https://doi.org/10.2307/2118454"
    symbols = ["SPY", "SHY", "GLD"]
    trade_symbols = ["SPY", "GLD"]
    params = {'gauge': 'SPY', 'risk_on': 'SPY', 'risk_off': 'GLD', 'k': 2, 'vol_n': 50, 'hi': 1.75, 'lo': 0.8, 'move': 0.005, 'mode': 'filter', 'hold': 5, 'trend': 200, 'freq': 'D'}
    overlays = ['vol_target', 'atr_filter']
