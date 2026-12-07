"""Backlog idea #820 (sma_cross). Generated from research/backlog.jsonl.

Hold while the 50-day average is above the 200-day on 10 industry ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 820
    family = "sma_cross"
    description = "Hold while the 50-day average is above the 200-day on 10 industry ETFs."
    source = "Brock, Lakonishok & LeBaron, 'Simple Technical Trading Rules' (J. Finance 1992) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {}
    overlays = []
