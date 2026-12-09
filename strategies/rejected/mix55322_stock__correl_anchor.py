"""Backlog idea #55322 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix54745_stock_bond_corr_regime; sp1_correlation_regime_27929; sp2_anchor_52w_37839.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55322
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix54745_stock_bond_corr_regime; sp1_correlation_regime_27929; sp2_anchor_52w_37839."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "SMH", "QQQ", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IWM", "QLD", "GLD"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH', 'QQQ', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 26, 'trend': 250}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 252, 'q': 0.75, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'anchor_52w', 'symbols': ['IWM', 'QLD', 'GLD'], 'params': {'anchor': 'IWM', 'risk_on': 'QLD', 'risk_off': 'GLD', 'window': 252, 'hist': 'all', 'beta': 0.25, 'mode': 'rank', 'freq': 'W', 'lookback': 756, 'q': 0.3}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
