"""Backlog idea #431852 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix372867_correlation_regime; ix371171_wf_model; ix376482_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431852
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix372867_correlation_regime; ix371171_wf_model; ix376482_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "TLT", "QQQ", "IEF", "SPY", "SMH", "QLD"]
    trade_symbols = ["UPRO", "TLT", "XLK", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 126, 'q': 0.8, 'trend': 320, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'wf_model', 'symbols': ['XLK'], 'params': {'model': 'elastic_net', 'refit': 101, 'thr': 0.44}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'IEF', 'SPY', 'SMH', 'QLD'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 5, 'trend': 108}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': False}
    overlays = []
