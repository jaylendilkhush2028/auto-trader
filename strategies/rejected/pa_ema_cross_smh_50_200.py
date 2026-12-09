"""Backlog idea #12898 (ema_cross). Generated from research/backlog.jsonl.

[13 EMA crossover] Long while the fast EMA is above the slow EMA. On SMH (daily), settings {'fast': 50, 'slow': 200}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12898
    family = "ema_cross"
    description = "[13 EMA crossover] Long while the fast EMA is above the slow EMA. On SMH (daily), settings {'fast': 50, 'slow': 200}."
    source = "Brock, Lakonishok & LeBaron, 'Simple Technical Trading Rules' (J. Finance 1992) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'fast': 50, 'slow': 200}
    overlays = []
