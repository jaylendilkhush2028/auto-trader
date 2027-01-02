"""Backlog idea #499747 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 50 -> 75; mom_n 126 -> 88; mom_n 88 -> 176.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499747
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 50 -> 75; mom_n 126 -> 88; mom_n 88 -> 176."
    source = "Sprint 24 variation of tested idea lap_4ae5d827a2e5_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'disp_n': 75, 'lookback': 1260, 'q': 0.3, 'mom_n': 176, 'skip': 2, 'top_k': 5, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}
    overlays = ['scale_out']
