"""Backlog idea #499763 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 252 -> 315; disp_n 21 -> 26.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499763
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 252 -> 315; disp_n 21 -> 26."
    source = "Sprint 24 variation of tested idea lap_103ce8b71563_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'GLD', 'disp_n': 26, 'lookback': 756, 'q': 0.6, 'mom_n': 315, 'skip': 0, 'top_k': 4, 'high_mode': 'index', 'rev_n': 302, 'freq': 'W'}
    overlays = ['atr_size']
