"""Backlog idea #12900 (ema_cross). Generated from research/backlog.jsonl.

[13 EMA crossover] Long while the fast EMA is above the slow EMA. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12900
    family = "ema_cross"
    description = "[13 EMA crossover] Long while the fast EMA is above the slow EMA. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published."
    source = "Brock, Lakonishok & LeBaron, 'Simple Technical Trading Rules' (J. Finance 1992) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {}
    overlays = []
