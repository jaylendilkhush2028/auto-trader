"""Backlog idea #8635 (sma_band). Generated from research/backlog.jsonl.

Hold TQQQ above its 200-day average with a 5% band
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8635
    family = "sma_band"
    description = "Hold TQQQ above its 200-day average with a 5% band"
    source = "Brock, Lakonishok & LeBaron (1992) band filter; Faber (2007) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'n': 200, 'band': 0.05}
    overlays = []
