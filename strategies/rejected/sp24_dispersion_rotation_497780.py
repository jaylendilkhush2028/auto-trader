"""Backlog idea #500017 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: IEF -> SHY; mom_n 252 -> 504; q 0.6 -> 0.75.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500017
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: IEF -> SHY; mom_n 252 -> 504; q 0.6 -> 0.75."
    source = "Sprint 24 variation of tested idea lap_28d0db632443_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "SPY", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'SHY', 'disp_n': 21, 'lookback': 1134, 'q': 0.75, 'mom_n': 504, 'skip': 21, 'top_k': 3, 'high_mode': 'off', 'rev_n': 151, 'freq': 'M'}
    overlays = []
