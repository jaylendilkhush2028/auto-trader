"""Backlog idea #499759 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: lookback 1260 -> 2520; disp_n 63 -> 44; mom_n 126 -> 252.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499759
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: lookback 1260 -> 2520; disp_n 63 -> 44; mom_n 126 -> 252."
    source = "Sprint 24 variation of tested idea lap_d7e9bfd533f5_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'disp_n': 44, 'lookback': 2520, 'q': 0.3, 'mom_n': 252, 'skip': 3, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 756, 'freq': 'M'}
    overlays = ['market_trend']
