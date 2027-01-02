"""Backlog idea #499918 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: SHY -> GLD; skip 5 -> 4; skip 4 -> 6.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499918
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: SHY -> GLD; skip 5 -> 4; skip 4 -> 6."
    source = "Sprint 24 variation of tested idea lap_036b92bebf47_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "SPY", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'disp_n': 12, 'lookback': 252, 'q': 0.48, 'mom_n': 252, 'skip': 6, 'top_k': 3, 'high_mode': 'off', 'rev_n': 252, 'freq': 'M'}
    overlays = ['vol_target']
