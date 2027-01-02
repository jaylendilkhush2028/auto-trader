"""Backlog idea #499782 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: lookback 1260 -> 882; mom_n 126 -> 158; top_k 4 -> 2.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499782
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: lookback 1260 -> 882; mom_n 126 -> 158; top_k 4 -> 2."
    source = "Sprint 24 variation of tested idea lap_3e8c072e407d_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IWM", "SHY", "UPRO"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'disp_n': 63, 'lookback': 882, 'q': 0.3, 'mom_n': 158, 'skip': 5, 'top_k': 2, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}
    overlays = ['market_trend']
