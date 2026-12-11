"""Backlog idea #134666 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: skip 5 -> 8; add overlay crash_vol; rev_n 302 -> 242.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 134666
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: skip 5 -> 8; add overlay crash_vol; rev_n 302 -> 242."
    source = "Sprint 11 variation of tested idea lap_a4dc7a2205c3_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY", "TLT"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'disp_n': 63, 'lookback': 504, 'q': 0.8, 'mom_n': 63, 'skip': 8, 'top_k': 4, 'high_mode': 'index', 'rev_n': 242, 'freq': 'M'}
    overlays = ['crash_vol']
