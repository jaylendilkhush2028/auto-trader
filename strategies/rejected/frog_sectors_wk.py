"""Backlog idea #286 (xs_frog_in_pan). Generated from research/backlog.jsonl.

Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), weekly on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 286
    family = "xs_frog_in_pan"
    description = "Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), weekly on the 9 SPDR sectors."
    source = "Da, Gurun & Warachka, 'Frog in the Pan: Continuous Information and Momentum' (RFS 2014) https://doi.org/10.1093/rfs/hhu003"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {'freq': 'W'}
    overlays = []
