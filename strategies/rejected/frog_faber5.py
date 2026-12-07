"""Backlog idea #700 (xs_frog_in_pan). Generated from research/backlog.jsonl.

Hold top 2 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on Faber's 5 asset classes.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 700
    family = "xs_frog_in_pan"
    description = "Hold top 2 momentum ETFs whose gains came in many small steps (frog in the pan), monthly on Faber's 5 asset classes."
    source = "Da, Gurun & Warachka, 'Frog in the Pan: Continuous Information and Momentum' (RFS 2014) https://doi.org/10.1093/rfs/hhu003"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC"]
    trade_symbols = []
    params = {'top_k': 2}
    overlays = []
