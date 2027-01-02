"""Backlog idea #499742 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay vol_target; GLD -> SHY; top_k 3 -> 6.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499742
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay vol_target; GLD -> SHY; top_k 3 -> 6."
    source = "Sprint 24 variation of tested idea lap_afabe076b2f0_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'SHY', 'disp_n': 63, 'lookback': 252, 'q': 0.4, 'mom_n': 70, 'skip': 5, 'top_k': 6, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}
    overlays = ['market_trend', 'vol_target']
