"""Backlog idea #500005 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: GLD -> TLT; lookback 756 -> 1512; disp_n 12 -> 8.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500005
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: GLD -> TLT; lookback 756 -> 1512; disp_n 12 -> 8."
    source = "Sprint 24 variation of tested idea lap_f7927e463712_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY", "TLT"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'disp_n': 8, 'lookback': 1512, 'q': 0.6, 'mom_n': 252, 'skip': 0, 'top_k': 4, 'high_mode': 'index', 'rev_n': 504, 'freq': 'W'}
    overlays = ['crash_vol']
