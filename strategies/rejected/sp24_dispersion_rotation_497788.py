"""Backlog idea #500025 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 252 -> 176; SSO -> SPY; mom_n 189 -> 378.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500025
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 252 -> 176; SSO -> SPY; mom_n 189 -> 378."
    source = "Sprint 24 variation of tested idea lap_1b9abfe7fd61_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY", "GLD"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'GLD', 'disp_n': 10, 'lookback': 630, 'q': 0.6, 'mom_n': 378, 'skip': 0, 'top_k': 2, 'high_mode': 'index', 'rev_n': 176, 'freq': 'M'}
    overlays = ['vol_target', 'crash_vol']
