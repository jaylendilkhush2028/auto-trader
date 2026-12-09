"""Backlog idea #100689 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp8_stock_bond_corr_regime_89443; sp2_breadth_regime_34030; sp1_correlation_regime_28935; sp1_lead_lag_23087.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100689
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp8_stock_bond_corr_regime_89443; sp2_breadth_regime_34030; sp1_correlation_regime_28935; sp1_lead_lag_23087."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "GLD", "SMH", "SHY", "IWM", "EFA", "EEM", "VNQ", "DBC", "IEF", "XLK", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "HYG"]
    trade_symbols = ["SMH", "SHY", "TQQQ", "GLD", "UPRO", "TLT"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'GLD', 'SMH', 'SHY'], 'params': {'eq': 'SMH', 'bond': 'SHY', 'n': 13, 'trend': 600}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100, 'threshold': 0.4, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 10, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
