"""Backlog idea #499957 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 630 -> 441; lookback 252 -> 176.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499957
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 630 -> 441; lookback 252 -> 176."
    source = "Sprint 24 variation of tested idea lap_b18c0b810086_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'IEF', 'disp_n': 94, 'lookback': 176, 'q': 0.4, 'mom_n': 63, 'skip': 5, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 441, 'freq': 'M'}
    overlays = ['vol_target', 'market_trend']
