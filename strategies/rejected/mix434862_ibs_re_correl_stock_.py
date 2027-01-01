"""Backlog idea #434862 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix378212_ibs_reversion; sp23_correlation_regime_432077; sp23_stock_bond_corr_regime_431937.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434862
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix378212_ibs_reversion; sp23_correlation_regime_432077; sp23_stock_bond_corr_regime_431937."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "SHY"]
    trade_symbols = ["TQQQ", "SPY", "SHY", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'SHY', 'n': 8, 'lookback': 126, 'q': 0.75, 'trend': 400, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 8, 'trend': 100}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
