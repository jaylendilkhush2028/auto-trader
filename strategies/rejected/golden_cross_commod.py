"""Backlog idea #443 (sma_cross). Generated from research/backlog.jsonl.

Hold while the 50-day average is above the 200-day on 6 commodity ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 443
    family = "sma_cross"
    description = "Hold while the 50-day average is above the 200-day on 6 commodity ETFs."
    source = "Brock, Lakonishok & LeBaron, 'Simple Technical Trading Rules' (J. Finance 1992) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    trade_symbols = []
    params = {}
    overlays = []
