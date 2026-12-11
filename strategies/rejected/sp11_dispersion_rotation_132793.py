"""Backlog idea #134572 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: drop overlay market_trend; q 0.3 -> 0.24; lookback 1260 -> 1575.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 134572
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: drop overlay market_trend; q 0.3 -> 0.24; lookback 1260 -> 1575."
    source = "Sprint 11 variation of tested idea lap_3e8c072e407d_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IWM", "SHY", "UPRO"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'disp_n': 63, 'lookback': 1575, 'q': 0.24, 'mom_n': 126, 'skip': 5, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}
    overlays = []
