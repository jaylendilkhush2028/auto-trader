"""Backlog idea #500031 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 202 -> 162; lookback 756 -> 529; GLD -> TLT.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500031
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: rev_n 202 -> 162; lookback 756 -> 529; GLD -> TLT."
    source = "Sprint 24 variation of tested idea lap_f284e273ff2a_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "TLT"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'TLT', 'disp_n': 63, 'lookback': 529, 'q': 0.4, 'mom_n': 403, 'skip': 0, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 162, 'freq': 'M'}
    overlays = ['vol_target', 'market_trend', 'atr_size']
