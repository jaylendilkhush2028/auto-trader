"""Backlog idea #499738 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 63 -> 79; q 0.8 -> 0.64.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499738
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 63 -> 79; q 0.8 -> 0.64."
    source = "Sprint 24 variation of tested idea lap_efb560102838_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'disp_n': 63, 'lookback': 756, 'q': 0.64, 'mom_n': 79, 'skip': 4, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}
    overlays = ['scale_out']
