"""Backlog idea #39585 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto13731_ibs_reversion; sp2_stock_bond_corr_regime_32925; sp1_correlation_regime_28488; sp1_wf_model_27555.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39585
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto13731_ibs_reversion; sp2_stock_bond_corr_regime_32925; sp1_correlation_regime_28488; sp1_wf_model_27555."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLK", "TLT", "SPY", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SHY"]
    trade_symbols = ["SMH", "QLD", "TLT", "SSO", "SHY", "XLK"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.3, 'exit': 0.7, 'max_hold': 2, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 12, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'SHY', 'n': 15, 'lookback': 252, 'q': 0.85, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'wf_model', 'symbols': ['XLK'], 'params': {'model': 'lda', 'thr': 0.44, 'min_train': 625}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
