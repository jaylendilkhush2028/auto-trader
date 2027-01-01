"""Backlog idea #380050 (volume_reversal). Generated from research/backlog.jsonl.

Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: vol_n 50 -> 80; + market trend exit.
Why it might work: high-volume moves are mostly liquidity trades that market makers are paid to absorb, so they reverse; low-volume moves carry information and continue, so the same drop means opposite things.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 380050
    family = "volume_reversal"
    description = "Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: vol_n 50 -> 80; + market trend exit."
    source = "Campbell, Grossman & Wang, 'Trading volume and serial correlation in stock returns' (QJE 1993); Llorente, Michaely, Saar & Wang (RFS 2002) https://doi.org/10.2307/2118454"
    symbols = ["DIA", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'k': 1, 'vol_n': 80, 'hi': 2.0, 'lo': 0.8, 'move': 0.0, 'mode': 'filter', 'hold': 2, 'trend': 50, 'freq': 'W'}
    overlays = ['market_trend']
