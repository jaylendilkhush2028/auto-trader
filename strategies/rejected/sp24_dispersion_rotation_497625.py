"""Backlog idea #499862 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 252 -> 202; top_k 2 -> 3.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499862
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 252 -> 202; top_k 2 -> 3."
    source = "Sprint 24 variation of tested idea lap_bc8d86305969_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'disp_n': 10, 'lookback': 252, 'q': 0.6, 'mom_n': 202, 'skip': 5, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 252, 'freq': 'M'}
    overlays = ['vol_target']
