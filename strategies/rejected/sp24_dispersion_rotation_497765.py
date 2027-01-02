"""Backlog idea #500002 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: TQQQ -> XLY; rev_n 126 -> 88.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500002
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: TQQQ -> XLY; rev_n 126 -> 88."
    source = "Sprint 24 variation of tested idea lap_0983b2f44570_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLY', 'risk_off': 'TLT', 'disp_n': 42, 'lookback': 252, 'q': 0.5, 'mom_n': 252, 'skip': 0, 'top_k': 1, 'high_mode': 'off', 'rev_n': 88, 'freq': 'W'}
    overlays = ['vol_target', 'breakeven']
