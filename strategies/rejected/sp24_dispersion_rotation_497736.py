"""Backlog idea #499973 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 252 -> 315; QQQ -> SMH.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499973
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 252 -> 315; QQQ -> SMH."
    source = "Sprint 24 variation of tested idea lap_036b92bebf47_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "SPY", "SHY", "SMH"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'disp_n': 12, 'lookback': 252, 'q': 0.48, 'mom_n': 252, 'skip': 5, 'top_k': 3, 'high_mode': 'off', 'rev_n': 315, 'freq': 'M'}
    overlays = ['vol_target']
