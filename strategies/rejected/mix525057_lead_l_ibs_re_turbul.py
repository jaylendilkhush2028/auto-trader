"""Backlog idea #525057 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_shy; sp25_ibs_reversion_513252; sp24_turbulence_regime_498441.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 525057
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_shy; sp25_ibs_reversion_513252; sp24_turbulence_regime_498441."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["TQQQ", "SHY", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.25, 'exit': 0.876, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'turbulence_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'lookback': 756, 'smooth': 21, 'rank_n': 504, 'off_q': 0.9, 'on_q': 0.8, 'risk_on': 'TQQQ', 'risk_off': 'cash', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
