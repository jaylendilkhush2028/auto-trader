"""Backlog idea #500033 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: IEF -> SHY; mom_n 252 -> 378; rev_n 252 -> 378.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500033
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: IEF -> SHY; mom_n 252 -> 378; rev_n 252 -> 378."
    source = "Sprint 24 variation of tested idea lap_f0accdd701d5_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'SHY', 'disp_n': 63, 'lookback': 1260, 'q': 0.8, 'mom_n': 378, 'skip': 0, 'top_k': 2, 'high_mode': 'reversal', 'rev_n': 378, 'freq': 'M'}
    overlays = ['atr_filter']
