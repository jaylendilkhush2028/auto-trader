"""Backlog idea #372938 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | slight adjustment: q 0.3 -> 0.375.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372938
    family = "dispersion_rotation"
    description = "dispersion_rotation | slight adjustment: q 0.3 -> 0.375."
    source = "Sprint 11 variation of tested idea lap_6973afe3b70c_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TQQQ"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'disp_n': 42, 'lookback': 252, 'q': 0.375, 'mom_n': 126, 'skip': 21, 'top_k': 6, 'high_mode': 'reversal', 'rev_n': 126, 'freq': 'M'}
    overlays = ['vol_target']
