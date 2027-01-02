"""Backlog idea #499719 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: UPRO -> QQQ; QQQ -> DIA.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499719
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: UPRO -> QQQ; QQQ -> DIA."
    source = "Sprint 24 variation of tested idea lap_cc6b584139af_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "DIA"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'TLT', 'disp_n': 21, 'lookback': 756, 'q': 0.5, 'mom_n': 189, 'skip': 0, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 252, 'freq': 'M'}
    overlays = ['atr_size']
