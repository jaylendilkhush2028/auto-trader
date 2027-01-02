"""Backlog idea #500015 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 5 -> 6; XLK -> UPRO; mom_n 189 -> 132.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500015
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 5 -> 6; XLK -> UPRO; mom_n 189 -> 132."
    source = "Sprint 24 variation of tested idea lap_41afcf0b8a1e_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "UPRO"]
    trade_symbols = ["UPRO", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'disp_n': 6, 'lookback': 202, 'q': 0.99, 'mom_n': 132, 'skip': 21, 'top_k': 4, 'high_mode': 'index', 'rev_n': 126, 'freq': 'M'}
    overlays = ['vol_target']
