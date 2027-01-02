"""Backlog idea #500008 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: q 0.6 -> 0.9; rev_n 126 -> 101; QQQ -> DIA.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500008
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: q 0.6 -> 0.9; rev_n 126 -> 101; QQQ -> DIA."
    source = "Sprint 24 variation of tested idea lap_19dbc6bfe9f0_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SPY", "SHY", "DIA"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'SHY', 'disp_n': 63, 'lookback': 252, 'q': 0.9, 'mom_n': 189, 'skip': 5, 'top_k': 2, 'high_mode': 'index', 'rev_n': 101, 'freq': 'W'}
    overlays = ['vol_target']
