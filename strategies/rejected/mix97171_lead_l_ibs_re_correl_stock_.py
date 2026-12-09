"""Backlog idea #97171 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_22720; sp1_ibs_reversion_18967; auto57522_correlation_regime; sp8_stock_bond_corr_regime_88961.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97171
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_22720; sp1_ibs_reversion_18967; auto57522_correlation_regime; sp8_stock_bond_corr_regime_88961."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "XLK", "SHY", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "QQQ", "TLT", "IEF", "SPY", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "SMH", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XHB', 'XLK', 'SHY', 'TQQQ'], 'params': {'leader': 'XHB', 'n': 202, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 21, 'lookback': 504, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'IEF', 'SPY', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 4, 'trend': 338}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': False}
    overlays = []
