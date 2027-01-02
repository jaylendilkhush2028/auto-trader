"""Backlog idea #499982 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 252 -> 126; rev_n 126 -> 63; drop overlay vol_target.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499982
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 252 -> 126; rev_n 126 -> 63; drop overlay vol_target."
    source = "Sprint 24 variation of tested idea lap_63893bef2792_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "DIA"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'cash', 'disp_n': 42, 'lookback': 252, 'q': 0.4, 'mom_n': 189, 'skip': 21, 'top_k': 4, 'high_mode': 'index', 'rev_n': 63, 'freq': 'M'}
    overlays = ['kelly']
