"""Backlog idea #499971 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 21 -> 10; QQQ -> DIA; rev_n 126 -> 88.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499971
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 21 -> 10; QQQ -> DIA; rev_n 126 -> 88."
    source = "Sprint 24 variation of tested idea lap_cfa6982bad4b_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "DIA"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'SHY', 'disp_n': 10, 'lookback': 1260, 'q': 0.3, 'mom_n': 63, 'skip': 5, 'top_k': 2, 'high_mode': 'reversal', 'rev_n': 88, 'freq': 'W'}
    overlays = ['vol_target', 'market_trend']
