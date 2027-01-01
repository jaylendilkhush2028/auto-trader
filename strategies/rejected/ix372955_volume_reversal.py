"""Backlog idea #372955 (volume_reversal). Generated from research/backlog.jsonl.

Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: + breakeven exit.
Why it might work: high-volume moves are mostly liquidity trades that market makers are paid to absorb, so they reverse; low-volume moves carry information and continue, so the same drop means opposite things.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372955
    family = "volume_reversal"
    description = "Judge each market move by the volume behind it: buy index drops that come on unusually heavy volume (forced selling) and step aside after quiet, low-volume drops (informed selling) | slight adjustment: + breakeven exit."
    source = "Campbell, Grossman & Wang, 'Trading volume and serial correlation in stock returns' (QJE 1993); Llorente, Michaely, Saar & Wang (RFS 2002) https://doi.org/10.2307/2118454"
    symbols = ["IWM", "XLK", "IEF", "SPY"]
    trade_symbols = ["SPY", "IEF"]
    params = {'gauge': 'IWM', 'risk_on': 'SPY', 'risk_off': 'IEF', 'k': 1, 'vol_n': 200, 'hi': 1.5, 'lo': 0.9, 'move': 0.013, 'mode': 'filter', 'hold': 1, 'trend': 0, 'freq': 'D'}
    overlays = ['crash_vol', 'breakeven']
