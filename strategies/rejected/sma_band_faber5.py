"""Backlog idea #198 (sma_band). Generated from research/backlog.jsonl.

Hold above the 200-day with a 2% band to cut whipsaws on Faber's 5 asset classes.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 198
    family = "sma_band"
    description = "Hold above the 200-day with a 2% band to cut whipsaws on Faber's 5 asset classes."
    source = "Brock, Lakonishok & LeBaron (1992) band filter; Faber (2007) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC"]
    trade_symbols = []
    params = {}
    overlays = []
