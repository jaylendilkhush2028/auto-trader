"""Backlog idea #499701 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: top_k 4 -> 5; SSO -> IWM; drop overlay crash_vol.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499701
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: top_k 4 -> 5; SSO -> IWM; drop overlay crash_vol."
    source = "Sprint 24 variation of tested idea lap_f7927e463712_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY", "IWM"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IWM"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'IWM', 'risk_off': 'GLD', 'disp_n': 12, 'lookback': 756, 'q': 0.6, 'mom_n': 252, 'skip': 0, 'top_k': 5, 'high_mode': 'index', 'rev_n': 504, 'freq': 'W'}
    overlays = []
