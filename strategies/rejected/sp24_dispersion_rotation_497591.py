"""Backlog idea #499828 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: q 0.6 -> 0.75; mom_n 189 -> 132; q 0.75 -> 0.99.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499828
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: q 0.6 -> 0.75; mom_n 189 -> 132; q 0.75 -> 0.99."
    source = "Sprint 24 variation of tested idea lap_19dbc6bfe9f0_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SPY", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'SHY', 'disp_n': 63, 'lookback': 252, 'q': 0.99, 'mom_n': 132, 'skip': 5, 'top_k': 2, 'high_mode': 'index', 'rev_n': 126, 'freq': 'W'}
    overlays = ['vol_target']
