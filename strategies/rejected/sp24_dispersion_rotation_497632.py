"""Backlog idea #499869 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: QQQ -> XLY; rev_n 126 -> 63; lookback 1260 -> 2520.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499869
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: QQQ -> XLY; rev_n 126 -> 63; lookback 1260 -> 2520."
    source = "Sprint 24 variation of tested idea lap_711164aab765_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLY', 'risk_off': 'SHY', 'disp_n': 21, 'lookback': 2520, 'q': 0.3, 'mom_n': 63, 'skip': 6, 'top_k': 2, 'high_mode': 'reversal', 'rev_n': 63, 'freq': 'W'}
    overlays = ['vol_target']
