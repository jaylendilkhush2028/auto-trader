"""Backlog idea #38721 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_32803; sp1_lead_lag_23701; sp1_correlation_regime_28185; sp1_ibs_reversion_20253.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38721
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_32803; sp1_lead_lag_23701; sp1_correlation_regime_28185; sp1_ibs_reversion_20253."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "SMH", "HYG", "IEF", "SHY", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO"]
    trade_symbols = ["SMH", "TLT", "QLD", "SHY", "UPRO", "IEF", "XLK"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 26, 'trend': 500}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'SHY', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 756, 'q': 0.6, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
