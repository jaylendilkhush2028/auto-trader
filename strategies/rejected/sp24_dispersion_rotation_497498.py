"""Backlog idea #499735 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: SSO -> XLY; skip 21 -> 42; add overlay crash_vol.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499735
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: SSO -> XLY; skip 21 -> 42; add overlay crash_vol."
    source = "Sprint 24 variation of tested idea lap_28d0db632443_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLY', 'risk_off': 'IEF', 'disp_n': 21, 'lookback': 1134, 'q': 0.6, 'mom_n': 252, 'skip': 42, 'top_k': 3, 'high_mode': 'off', 'rev_n': 151, 'freq': 'M'}
    overlays = ['crash_vol']
