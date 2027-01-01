"""Backlog idea #430054 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix372962_panic_state_momentum; ix374640_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430054
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix372962_panic_state_momentum; ix374640_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD", "SPY", "TLT", "SSO", "SMH", "TQQQ"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'panic_state_momentum', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'market': 'QQQ', 'safe': 'GLD', 'bear_n': 252, 'bear_thr': -0.05, 'vol_n': 21, 'vol_q': 0.5, 'lookback': 1260, 'mom_n': 252, 'skip': 0, 'top_k': 1, 'panic_mode': 'off', 'rev_n': 302, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'SMH', 'XLK', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 125}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
