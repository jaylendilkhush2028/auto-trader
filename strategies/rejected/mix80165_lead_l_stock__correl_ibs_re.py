"""Backlog idea #80165 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_24180; sp2_stock_bond_corr_regime_32571; sp1_correlation_regime_28233; sp1_ibs_reversion_19308.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80165
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_24180; sp2_stock_bond_corr_regime_32571; sp1_correlation_regime_28233; sp1_ibs_reversion_19308."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "XLY", "TQQQ", "QQQ", "TLT", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "TLT", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'XLY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'TQQQ', 'SPY'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 9, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 10, 'lookback': 756, 'q': 0.75, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.438, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
