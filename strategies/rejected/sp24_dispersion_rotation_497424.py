"""Backlog idea #499661 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: top_k 4 -> 3; lookback 756 -> 1512.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499661
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: top_k 4 -> 3; lookback 756 -> 1512."
    source = "Sprint 24 variation of tested idea lap_d89b4fc68fb2_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'GLD', 'disp_n': 21, 'lookback': 1512, 'q': 0.6, 'mom_n': 403, 'skip': 0, 'top_k': 3, 'high_mode': 'index', 'rev_n': 504, 'freq': 'W'}
    overlays = []
