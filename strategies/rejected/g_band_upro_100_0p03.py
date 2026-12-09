"""Backlog idea #8508 (sma_band). Generated from research/backlog.jsonl.

Hold UPRO above its 100-day average with a 3% band
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8508
    family = "sma_band"
    description = "Hold UPRO above its 100-day average with a 3% band"
    source = "Brock, Lakonishok & LeBaron (1992) band filter; Faber (2007) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'n': 100, 'band': 0.03}
    overlays = []
