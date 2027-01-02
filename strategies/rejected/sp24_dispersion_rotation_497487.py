"""Backlog idea #499724 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: IEF -> GLD; skip 5 -> 4; disp_n 63 -> 50.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499724
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: IEF -> GLD; skip 5 -> 4; disp_n 63 -> 50."
    source = "Sprint 24 variation of tested idea lap_e0eb2c0d5a44_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QLD", "IEF", "GLD"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'disp_n': 50, 'lookback': 1260, 'q': 0.3, 'mom_n': 126, 'skip': 4, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 806, 'freq': 'M'}
    overlays = []
