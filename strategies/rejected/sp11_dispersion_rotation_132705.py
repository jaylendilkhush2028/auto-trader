"""Backlog idea #134484 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: drop overlay market_trend; XLK -> SSO; top_k 3 -> 6.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 134484
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: drop overlay market_trend; XLK -> SSO; top_k 3 -> 6."
    source = "Sprint 11 variation of tested idea lap_ef510fc09779_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SSO"]
    trade_symbols = ["SSO", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'cash', 'disp_n': 10, 'lookback': 252, 'q': 0.7, 'mom_n': 94, 'skip': 5, 'top_k': 6, 'high_mode': 'off', 'rev_n': 504, 'freq': 'M'}
    overlays = []
