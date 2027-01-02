"""Backlog idea #499646 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 38 -> 27; disp_n 10 -> 12; mom_n 27 -> 19.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499646
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 38 -> 27; disp_n 10 -> 12; mom_n 27 -> 19."
    source = "Sprint 24 variation of tested idea lap_8938832ea79a_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SPY", "SHY", "IEF"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'disp_n': 12, 'lookback': 1260, 'q': 0.3, 'mom_n': 19, 'skip': 0, 'top_k': 3, 'high_mode': 'index', 'rev_n': 252, 'freq': 'M'}
    overlays = ['vol_target', 'crash_vol']
