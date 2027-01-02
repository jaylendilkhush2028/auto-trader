"""Backlog idea #499790 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: top_k 4 -> 5; top_k 5 -> 2; mom_n 126 -> 252.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499790
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: top_k 4 -> 5; top_k 5 -> 2; mom_n 126 -> 252."
    source = "Sprint 24 variation of tested idea lap_e0eb2c0d5a44_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QLD", "IEF"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'disp_n': 63, 'lookback': 1260, 'q': 0.3, 'mom_n': 252, 'skip': 5, 'top_k': 2, 'high_mode': 'reversal', 'rev_n': 806, 'freq': 'M'}
    overlays = []
