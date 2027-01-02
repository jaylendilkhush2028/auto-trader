"""Backlog idea #499746 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: UPRO -> QLD; top_k 4 -> 6; skip 2 -> 1.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499746
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: UPRO -> QLD; top_k 4 -> 6; skip 2 -> 1."
    source = "Sprint 24 variation of tested idea lap_cd1b5f17adc7_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QLD"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'TLT', 'disp_n': 63, 'lookback': 1260, 'q': 0.3, 'mom_n': 126, 'skip': 1, 'top_k': 6, 'high_mode': 'reversal', 'rev_n': 806, 'freq': 'M'}
    overlays = ['market_trend', 'vol_target']
