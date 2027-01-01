"""Backlog idea #374796 (volume_reversal). Generated from research/backlog.jsonl.

Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: + atr filter exit.
Why it might work: high-volume moves are mostly liquidity trades that market makers are paid to absorb, so they reverse; low-volume moves carry information and continue, so the same drop means opposite things.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374796
    family = "volume_reversal"
    description = "Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: + atr filter exit."
    source = "Campbell, Grossman & Wang, 'Trading volume and serial correlation in stock returns' (QJE 1993); Llorente, Michaely, Saar & Wang (RFS 2002) https://doi.org/10.2307/2118454"
    symbols = ["IWM", "SSO", "GLD"]
    trade_symbols = ["SSO", "GLD"]
    params = {'gauge': 'IWM', 'risk_on': 'SSO', 'risk_off': 'GLD', 'k': 1, 'vol_n': 20, 'hi': 2.0, 'lo': 0.8, 'move': 0.0, 'mode': 'filter', 'hold': 1, 'trend': 50, 'freq': 'D'}
    overlays = ['atr_filter']
