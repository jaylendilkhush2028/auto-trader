"""Backlog idea #97103 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix54673_ibs_reversion; sp1_correlation_regime_27577; sp8_stock_bond_corr_regime_88811.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97103
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix54673_ibs_reversion; sp1_correlation_regime_27577; sp8_stock_bond_corr_regime_88811."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "GLD", "QQQ", "TLT", "SPY", "SSO", "SMH"]
    trade_symbols = ["TQQQ", "UPRO", "GLD", "SMH", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.64}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 12, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': False}
    overlays = []
