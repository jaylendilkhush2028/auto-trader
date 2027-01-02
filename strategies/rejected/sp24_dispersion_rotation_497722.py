"""Backlog idea #499959 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: drop overlay market_trend; XLK -> SSO; SSO -> XLY.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499959
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: drop overlay market_trend; XLK -> SSO; SSO -> XLY."
    source = "Sprint 24 variation of tested idea lap_b18c0b810086_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SSO"]
    trade_symbols = ["XLY", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLY', 'risk_off': 'IEF', 'disp_n': 94, 'lookback': 252, 'q': 0.4, 'mom_n': 63, 'skip': 5, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 630, 'freq': 'M'}
    overlays = ['vol_target']
