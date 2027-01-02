"""Backlog idea #499826 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 189 -> 236; disp_n 10 -> 15; q 0.7 -> 0.35.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499826
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 189 -> 236; disp_n 10 -> 15; q 0.7 -> 0.35."
    source = "Sprint 24 variation of tested idea lap_292641441fe1_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'cash', 'disp_n': 15, 'lookback': 252, 'q': 0.35, 'mom_n': 236, 'skip': 6, 'top_k': 4, 'high_mode': 'off', 'rev_n': 504, 'freq': 'M'}
    overlays = ['market_trend']
