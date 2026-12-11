"""Backlog idea #134463 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: top_k 4 -> 3; skip 21 -> 32.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 134463
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: top_k 4 -> 3; skip 21 -> 32."
    source = "Sprint 11 variation of tested idea lap_e777ea3cd4c4_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "UPRO", "TLT"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'disp_n': 84, 'lookback': 252, 'q': 0.48, 'mom_n': 126, 'skip': 32, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 126, 'freq': 'M'}
    overlays = ['crash_vol']
