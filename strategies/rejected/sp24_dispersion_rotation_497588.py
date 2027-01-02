"""Backlog idea #499825 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: GLD -> SHY; top_k 4 -> 3; add overlay crash_vol.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499825
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: GLD -> SHY; top_k 4 -> 3; add overlay crash_vol."
    source = "Sprint 24 variation of tested idea lap_103ce8b71563_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'SHY', 'disp_n': 21, 'lookback': 756, 'q': 0.6, 'mom_n': 252, 'skip': 0, 'top_k': 3, 'high_mode': 'index', 'rev_n': 302, 'freq': 'W'}
    overlays = ['atr_size', 'crash_vol']
