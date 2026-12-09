"""Backlog idea #43670 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_23917; sp1_correlation_regime_29606; sp1_ibs_reversion_18738; sp2_stock_bond_corr_regime_33104.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43670
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_23917; sp1_correlation_regime_29606; sp1_ibs_reversion_18738; sp2_stock_bond_corr_regime_33104."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "SHY", "SMH", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "QLD"]
    trade_symbols = ["SMH", "SHY", "IEF", "XLK", "TLT", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'SHY', 'SMH'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 21, 'lookback': 126, 'q': 0.7, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 5, 'trend': 225}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
