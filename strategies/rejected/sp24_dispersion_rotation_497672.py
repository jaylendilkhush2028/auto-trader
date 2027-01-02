"""Backlog idea #499909 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: SHY -> TLT; mom_n 126 -> 158; QLD -> UPRO.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499909
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: SHY -> TLT; mom_n 126 -> 158; QLD -> UPRO."
    source = "Sprint 24 variation of tested idea lap_6973afe3b70c_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "UPRO"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'disp_n': 42, 'lookback': 252, 'q': 0.3, 'mom_n': 158, 'skip': 21, 'top_k': 5, 'high_mode': 'reversal', 'rev_n': 126, 'freq': 'M'}
    overlays = ['vol_target']
