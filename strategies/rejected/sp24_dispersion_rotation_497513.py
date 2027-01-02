"""Backlog idea #499750 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay vol_target; add overlay market_trend; rev_n 504 -> 630.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499750
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay vol_target; add overlay market_trend; rev_n 504 -> 630."
    source = "Sprint 24 variation of tested idea lap_1e36e67a0804_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'cash', 'disp_n': 6, 'lookback': 504, 'q': 0.7, 'mom_n': 21, 'skip': 0, 'top_k': 4, 'high_mode': 'off', 'rev_n': 630, 'freq': 'M'}
    overlays = ['vol_target', 'market_trend']
