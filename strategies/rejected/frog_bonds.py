"""Backlog idea #543 (xs_frog_in_pan). Generated from research/backlog.jsonl.

Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on 8 bond ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 543
    family = "xs_frog_in_pan"
    description = "Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on 8 bond ETFs."
    source = "Da, Gurun & Warachka, 'Frog in the Pan: Continuous Information and Momentum' (RFS 2014) https://doi.org/10.1093/rfs/hhu003"
    symbols = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB"]
    trade_symbols = []
    params = {}
    overlays = []
