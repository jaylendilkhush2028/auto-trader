"""Backlog idea #499815 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 252 -> 504; q 0.8 -> 0.99; IEF -> GLD.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499815
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 252 -> 504; q 0.8 -> 0.99; IEF -> GLD."
    source = "Sprint 24 variation of tested idea lap_f0accdd701d5_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'disp_n': 63, 'lookback': 1260, 'q': 0.99, 'mom_n': 252, 'skip': 0, 'top_k': 2, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}
    overlays = ['atr_filter']
