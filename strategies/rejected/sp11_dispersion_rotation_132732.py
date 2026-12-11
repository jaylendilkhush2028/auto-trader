"""Backlog idea #134511 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: mom_n 21 -> 26; lookback 504 -> 353; top_k 4 -> 5.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 134511
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: mom_n 21 -> 26; lookback 504 -> 353; top_k 4 -> 5."
    source = "Sprint 11 variation of tested idea lap_1e36e67a0804_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'cash', 'disp_n': 6, 'lookback': 353, 'q': 0.7, 'mom_n': 26, 'skip': 0, 'top_k': 5, 'high_mode': 'off', 'rev_n': 504, 'freq': 'M'}
    overlays = []
