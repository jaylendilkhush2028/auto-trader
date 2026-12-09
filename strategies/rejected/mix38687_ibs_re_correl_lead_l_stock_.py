"""Backlog idea #38687 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: evo29992_sp1_ibs_reversion_18491; sp1_correlation_regime_29695; sp1_lead_lag_23998; sp2_stock_bond_corr_regime_32834.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38687
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: evo29992_sp1_ibs_reversion_18491; sp1_correlation_regime_29695; sp1_lead_lag_23998; sp2_stock_bond_corr_regime_32834."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "SHY", "HYG", "TLT", "SPY", "IEF", "TQQQ", "QQQ", "SSO"]
    trade_symbols = ["XLK", "SMH", "SHY", "TQQQ", "IEF", "SSO"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.24, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.85, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 35, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'SHY'], 'params': {'eq': 'SSO', 'bond': 'SHY', 'n': 16, 'trend': 112}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': False}
    overlays = []
