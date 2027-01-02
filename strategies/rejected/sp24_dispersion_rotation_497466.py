"""Backlog idea #499703 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: skip 5 -> 10; rev_n 126 -> 189; SHY -> IEF.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499703
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: skip 5 -> 10; rev_n 126 -> 189; SHY -> IEF."
    source = "Sprint 24 variation of tested idea lap_19dbc6bfe9f0_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SPY", "SHY", "IEF"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'IEF', 'disp_n': 63, 'lookback': 252, 'q': 0.6, 'mom_n': 189, 'skip': 10, 'top_k': 2, 'high_mode': 'index', 'rev_n': 189, 'freq': 'W'}
    overlays = ['vol_target']
