"""Backlog idea #499723 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: UPRO -> QLD; QLD -> QQQ; disp_n 21 -> 32.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499723
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: UPRO -> QLD; QLD -> QQQ; disp_n 21 -> 32."
    source = "Sprint 24 variation of tested idea lap_cc6b584139af_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QLD", "QQQ"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'TLT', 'disp_n': 32, 'lookback': 756, 'q': 0.5, 'mom_n': 189, 'skip': 0, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 252, 'freq': 'M'}
    overlays = ['atr_size']
