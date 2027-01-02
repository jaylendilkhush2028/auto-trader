"""Backlog idea #499827 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 6 -> 3; add overlay vol_target.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499827
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 6 -> 3; add overlay vol_target."
    source = "Sprint 24 variation of tested idea lap_3248d5e7ccf6_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'TLT', 'disp_n': 3, 'lookback': 1260, 'q': 0.4, 'mom_n': 189, 'skip': 0, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 126, 'freq': 'M'}
    overlays = ['atr_size', 'vol_target']
