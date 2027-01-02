"""Backlog idea #499811 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 504 -> 756; lookback 252 -> 176; XLK -> TQQQ.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499811
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 504 -> 756; lookback 252 -> 176; XLK -> TQQQ."
    source = "Sprint 24 variation of tested idea lap_ef510fc09779_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'disp_n': 10, 'lookback': 176, 'q': 0.7, 'mom_n': 94, 'skip': 5, 'top_k': 3, 'high_mode': 'off', 'rev_n': 756, 'freq': 'M'}
    overlays = ['market_trend']
