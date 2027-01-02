"""Backlog idea #499888 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 12 -> 6; top_k 4 -> 6; q 0.6 -> 0.75.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499888
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 12 -> 6; top_k 4 -> 6; q 0.6 -> 0.75."
    source = "Sprint 24 variation of tested idea lap_f7927e463712_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'GLD', 'disp_n': 6, 'lookback': 756, 'q': 0.75, 'mom_n': 252, 'skip': 0, 'top_k': 6, 'high_mode': 'index', 'rev_n': 504, 'freq': 'W'}
    overlays = ['crash_vol']
