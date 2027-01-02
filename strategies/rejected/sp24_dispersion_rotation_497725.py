"""Backlog idea #499962 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 126 -> 158; add overlay crash_vol; TQQQ -> SMH.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499962
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 126 -> 158; add overlay crash_vol; TQQQ -> SMH."
    source = "Sprint 24 variation of tested idea lap_3d6dd787a158_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SMH"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'cash', 'disp_n': 5, 'lookback': 756, 'q': 0.8, 'mom_n': 94, 'skip': 21, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 158, 'freq': 'M'}
    overlays = ['vol_target', 'crash_vol']
