"""Backlog idea #499831 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: lookback 252 -> 126; XLK -> DIA; q 0.4 -> 0.2.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499831
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: lookback 252 -> 126; XLK -> DIA; q 0.4 -> 0.2."
    source = "Sprint 24 variation of tested idea lap_afabe076b2f0_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "DIA"]
    trade_symbols = ["DIA", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'GLD', 'disp_n': 63, 'lookback': 126, 'q': 0.2, 'mom_n': 70, 'skip': 5, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}
    overlays = ['market_trend']
