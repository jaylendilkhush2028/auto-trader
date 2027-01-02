"""Backlog idea #499896 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: TLT -> SHY; disp_n 21 -> 15; mom_n 189 -> 236.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499896
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: TLT -> SHY; disp_n 21 -> 15; mom_n 189 -> 236."
    source = "Sprint 24 variation of tested idea lap_cc6b584139af_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'disp_n': 15, 'lookback': 756, 'q': 0.5, 'mom_n': 236, 'skip': 0, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 252, 'freq': 'M'}
    overlays = ['atr_size']
