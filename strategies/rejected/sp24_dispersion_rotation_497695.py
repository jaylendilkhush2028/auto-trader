"""Backlog idea #499932 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: drop overlay crash_vol; UPRO -> XLK; top_k 3 -> 2.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499932
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: drop overlay crash_vol; UPRO -> XLK; top_k 3 -> 2."
    source = "Sprint 24 variation of tested idea lap_8938832ea79a_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SPY", "SHY", "IEF"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'IEF', 'disp_n': 10, 'lookback': 1260, 'q': 0.3, 'mom_n': 38, 'skip': 0, 'top_k': 2, 'high_mode': 'index', 'rev_n': 252, 'freq': 'M'}
    overlays = ['vol_target']
