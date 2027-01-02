"""Backlog idea #499910 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: q 0.3 -> 0.375; disp_n 42 -> 52.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499910
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: q 0.3 -> 0.375; disp_n 42 -> 52."
    source = "Sprint 24 variation of tested idea lap_36dd7637a421_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLY', 'risk_off': 'cash', 'disp_n': 52, 'lookback': 252, 'q': 0.375, 'mom_n': 63, 'skip': 5, 'top_k': 3, 'high_mode': 'index', 'rev_n': 252, 'freq': 'M'}
    overlays = ['breakeven']
