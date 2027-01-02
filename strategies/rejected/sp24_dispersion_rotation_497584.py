"""Backlog idea #499821 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: GLD -> SHY; skip 21 -> 10; lookback 504 -> 403.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499821
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: GLD -> SHY; skip 21 -> 10; lookback 504 -> 403."
    source = "Sprint 24 variation of tested idea lap_e7bdfbb17528_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "SPY", "TQQQ", "UPRO", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'disp_n': 21, 'lookback': 403, 'q': 0.8, 'mom_n': 21, 'skip': 10, 'top_k': 2, 'high_mode': 'off', 'rev_n': 302, 'freq': 'M'}
    overlays = ['vol_target']
