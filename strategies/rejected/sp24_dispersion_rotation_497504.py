"""Backlog idea #499741 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay crash_vol; rev_n 162 -> 202; GLD -> IEF.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499741
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay crash_vol; rev_n 162 -> 202; GLD -> IEF."
    source = "Sprint 24 variation of tested idea lap_9f7f11dc42ad_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SPY", "SSO", "IEF"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "SSO", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'IEF', 'disp_n': 10, 'lookback': 1260, 'q': 0.3, 'mom_n': 63, 'skip': 0, 'top_k': 3, 'high_mode': 'index', 'rev_n': 202, 'freq': 'M'}
    overlays = ['vol_target', 'crash_vol']
