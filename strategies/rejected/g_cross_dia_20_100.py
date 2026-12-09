"""Backlog idea #3424 (sma_cross). Generated from research/backlog.jsonl.

Hold DIA while its 20-day average is above its 100-day
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3424
    family = "sma_cross"
    description = "Hold DIA while its 20-day average is above its 100-day"
    source = "Brock, Lakonishok & LeBaron, 'Simple Technical Trading Rules' (J. Finance 1992) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
    symbols = ["DIA"]
    trade_symbols = []
    params = {'fast': 20, 'slow': 100}
    overlays = []
