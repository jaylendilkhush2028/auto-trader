"""Backlog idea #499865 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay vol_target; add overlay market_trend.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499865
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay vol_target; add overlay market_trend."
    source = "Sprint 24 variation of tested idea lap_10e4afd3c47d_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'cash', 'disp_n': 10, 'lookback': 504, 'q': 0.7, 'mom_n': 21, 'skip': 0, 'top_k': 4, 'high_mode': 'off', 'rev_n': 806, 'freq': 'M'}
    overlays = ['chandelier', 'vol_target', 'market_trend']
