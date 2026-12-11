"""Backlog idea #134478 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: SSO -> XLK; drop overlay crash_vol; GLD -> SHY.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 134478
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: SSO -> XLK; drop overlay crash_vol; GLD -> SHY."
    source = "Sprint 11 variation of tested idea lap_f7927e463712_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'SHY', 'disp_n': 12, 'lookback': 756, 'q': 0.6, 'mom_n': 252, 'skip': 0, 'top_k': 4, 'high_mode': 'index', 'rev_n': 504, 'freq': 'W'}
    overlays = []
