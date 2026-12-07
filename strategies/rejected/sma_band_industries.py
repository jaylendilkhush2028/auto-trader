"""Backlog idea #821 (sma_band). Generated from research/backlog.jsonl.

Hold above the 200-day with a 2% band to cut whipsaws on 10 industry ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 821
    family = "sma_band"
    description = "Hold above the 200-day with a 2% band to cut whipsaws on 10 industry ETFs."
    source = "Brock, Lakonishok & LeBaron (1992) band filter; Faber (2007) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {}
    overlays = []
