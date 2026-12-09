"""Backlog idea #3372 (xs_frog_in_pan). Generated from research/backlog.jsonl.

Top 2 of 18 country ETFs by 126-day momentum built from many small gains
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3372
    family = "xs_frog_in_pan"
    description = "Top 2 of 18 country ETFs by 126-day momentum built from many small gains"
    source = "Da, Gurun & Warachka, 'Frog in the Pan: Continuous Information and Momentum' (RFS 2014) https://doi.org/10.1093/rfs/hhu003"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {'n': 126, 'top_k': 2}
    overlays = []
