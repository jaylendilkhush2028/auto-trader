"""Backlog idea #134469 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: drop overlay vol_target; TQQQ -> DIA; skip 21 -> 10.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 134469
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: drop overlay vol_target; TQQQ -> DIA; skip 21 -> 10."
    source = "Sprint 11 variation of tested idea lap_3d6dd787a158_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "DIA"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'cash', 'disp_n': 5, 'lookback': 756, 'q': 0.8, 'mom_n': 94, 'skip': 10, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 126, 'freq': 'M'}
    overlays = []
