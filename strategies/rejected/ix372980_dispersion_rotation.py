"""Backlog idea #372980 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | slight adjustment: rev_n 302 -> 378.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372980
    family = "dispersion_rotation"
    description = "dispersion_rotation | slight adjustment: rev_n 302 -> 378."
    source = "Sprint 8 variation of tested idea lap_a4dc7a2205c3_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY", "TLT"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'disp_n': 63, 'lookback': 504, 'q': 0.99, 'mom_n': 63, 'skip': 5, 'top_k': 6, 'high_mode': 'index', 'rev_n': 378, 'freq': 'M'}
    overlays = ['crash_vol']
