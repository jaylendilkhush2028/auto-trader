"""Backlog idea #499664 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: top_k 3 -> 6; IWM -> XLK; add overlay market_trend.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499664
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: top_k 3 -> 6; IWM -> XLK; add overlay market_trend."
    source = "Sprint 24 variation of tested idea lap_f1a7a9096e3e_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "SPY", "IWM"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'GLD', 'disp_n': 10, 'lookback': 252, 'q': 0.6, 'mom_n': 252, 'skip': 5, 'top_k': 6, 'high_mode': 'off', 'rev_n': 315, 'freq': 'M'}
    overlays = ['vol_target', 'market_trend']
