"""Backlog idea #499773 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay crash_vol; SMH -> SPY.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499773
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay crash_vol; SMH -> SPY."
    source = "Sprint 24 variation of tested idea lap_072ab21fe205_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'cash', 'disp_n': 5, 'lookback': 504, 'q': 0.8, 'mom_n': 76, 'skip': 0, 'top_k': 2, 'high_mode': 'index', 'rev_n': 504, 'freq': 'M'}
    overlays = ['crash_vol']
