"""Backlog idea #499923 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 189 -> 94; SHY -> GLD.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499923
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 189 -> 94; SHY -> GLD."
    source = "Sprint 24 variation of tested idea lap_11a4a7c050ed_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "GLD"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'GLD', 'disp_n': 10, 'lookback': 2016, 'q': 0.8, 'mom_n': 94, 'skip': 5, 'top_k': 1, 'high_mode': 'index', 'rev_n': 252, 'freq': 'M'}
    overlays = ['vol_target']
