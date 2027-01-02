"""Backlog idea #499758 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: SSO -> XLY; mom_n 63 -> 44.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499758
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: SSO -> XLY; mom_n 63 -> 44."
    source = "Sprint 24 variation of tested idea lap_6e61e2dd4784_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SPY", "SSO"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLY', 'risk_off': 'cash', 'disp_n': 42, 'lookback': 252, 'q': 0.3, 'mom_n': 44, 'skip': 5, 'top_k': 3, 'high_mode': 'index', 'rev_n': 252, 'freq': 'M'}
    overlays = ['vol_target', 'market_trend']
