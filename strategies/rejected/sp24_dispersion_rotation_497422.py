"""Backlog idea #499659 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 315 -> 472.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499659
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 315 -> 472."
    source = "Sprint 24 variation of tested idea lap_09868092c241_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'IWM', 'risk_off': 'SHY', 'disp_n': 63, 'lookback': 504, 'q': 0.9, 'mom_n': 202, 'skip': 0, 'top_k': 3, 'high_mode': 'off', 'rev_n': 472, 'freq': 'M'}
    overlays = ['breakeven']
