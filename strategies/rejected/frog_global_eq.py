"""Backlog idea #214 (xs_frog_in_pan). Generated from research/backlog.jsonl.

Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on 6 global equity ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 214
    family = "xs_frog_in_pan"
    description = "Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on 6 global equity ETFs."
    source = "Da, Gurun & Warachka, 'Frog in the Pan: Continuous Information and Momentum' (RFS 2014) https://doi.org/10.1093/rfs/hhu003"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ"]
    trade_symbols = []
    params = {}
    overlays = []
