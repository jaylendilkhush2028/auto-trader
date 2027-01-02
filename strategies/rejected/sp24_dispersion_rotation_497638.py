"""Backlog idea #499875 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: lookback 756 -> 1134; rev_n 504 -> 353; mom_n 79 -> 55.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499875
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: lookback 756 -> 1134; rev_n 504 -> 353; mom_n 79 -> 55."
    source = "Sprint 24 variation of tested idea lap_d7062a1b3425_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'TLT', 'disp_n': 101, 'lookback': 1134, 'q': 0.8, 'mom_n': 55, 'skip': 5, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 353, 'freq': 'M'}
    overlays = ['vol_target']
