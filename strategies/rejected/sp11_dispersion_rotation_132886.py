"""Backlog idea #134665 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: drop overlay vol_target.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 134665
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: drop overlay vol_target."
    source = "Sprint 11 variation of tested idea lap_254b3a3923e4_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'GLD', 'disp_n': 63, 'lookback': 756, 'q': 0.4, 'mom_n': 158, 'skip': 0, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 252, 'freq': 'M'}
    overlays = []
