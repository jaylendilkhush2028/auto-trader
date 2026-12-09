"""Backlog idea #2731 (xs_frog_in_pan). Generated from research/backlog.jsonl.

Top 1 of 10 industry ETFs by 252-day momentum built from many small gains
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2731
    family = "xs_frog_in_pan"
    description = "Top 1 of 10 industry ETFs by 252-day momentum built from many small gains"
    source = "Da, Gurun & Warachka, 'Frog in the Pan: Continuous Information and Momentum' (RFS 2014) https://doi.org/10.1093/rfs/hhu003"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {'n': 252, 'top_k': 1}
    overlays = []
