"""Backlog idea #499651 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: QQQ -> XLY; mom_n 21 -> 42.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499651
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: QQQ -> XLY; mom_n 21 -> 42."
    source = "Sprint 24 variation of tested idea lap_bf84f56d174f_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLY', 'risk_off': 'SHY', 'disp_n': 63, 'lookback': 1260, 'q': 0.21, 'mom_n': 42, 'skip': 21, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 252, 'freq': 'W'}
    overlays = ['vol_target', 'crash_vol']
