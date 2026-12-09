"""Backlog idea #53276 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20831; sp2_stock_bond_corr_regime_34040; sp5_amihud_regime_51149; sp2_correlation_regime_34642.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53276
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20831; sp2_stock_bond_corr_regime_34040; sp5_amihud_regime_51149; sp2_correlation_regime_34642."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "IEF", "SSO", "SPY", "IWM", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["TQQQ", "QQQ", "IEF", "SSO", "SHY", "XLK"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'SSO', 'SPY'], 'params': {'eq': 'SSO', 'bond': 'IEF', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF', 'SSO']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SSO', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'SSO', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.7, 'mode': 'avoid', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'IEF', 'n': 30, 'lookback': 110, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': False}
    overlays = []
