"""Backlog idea #500016 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: q 0.6 -> 0.48; q 0.48 -> 0.72.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500016
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: q 0.6 -> 0.48; q 0.48 -> 0.72."
    source = "Sprint 24 variation of tested idea lap_fd899861d443_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'TLT', 'disp_n': 21, 'lookback': 252, 'q': 0.72, 'mom_n': 252, 'skip': 21, 'top_k': 4, 'high_mode': 'index', 'rev_n': 403, 'freq': 'W'}
    overlays = ['market_trend']
