"""Backlog idea #499958 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: top_k 3 -> 2; skip 5 -> 4; mom_n 189 -> 378.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499958
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: top_k 3 -> 2; skip 5 -> 4; mom_n 189 -> 378."
    source = "Sprint 24 variation of tested idea lap_3132fc8e6448_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'cash', 'disp_n': 10, 'lookback': 252, 'q': 0.7, 'mom_n': 378, 'skip': 4, 'top_k': 2, 'high_mode': 'off', 'rev_n': 630, 'freq': 'M'}
    overlays = ['atr_size']
