"""Backlog idea #499843 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 504 -> 403; q 0.8 -> 0.64; disp_n 5 -> 4.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499843
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 504 -> 403; q 0.8 -> 0.64; disp_n 5 -> 4."
    source = "Sprint 24 variation of tested idea lap_072ab21fe205_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'cash', 'disp_n': 4, 'lookback': 504, 'q': 0.64, 'mom_n': 76, 'skip': 0, 'top_k': 2, 'high_mode': 'index', 'rev_n': 403, 'freq': 'M'}
    overlays = []
