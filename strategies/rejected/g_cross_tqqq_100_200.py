"""Backlog idea #8696 (sma_cross). Generated from research/backlog.jsonl.

Hold TQQQ while its 100-day average is above its 200-day
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8696
    family = "sma_cross"
    description = "Hold TQQQ while its 100-day average is above its 200-day"
    source = "Brock, Lakonishok & LeBaron, 'Simple Technical Trading Rules' (J. Finance 1992) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'fast': 100, 'slow': 200}
    overlays = []
