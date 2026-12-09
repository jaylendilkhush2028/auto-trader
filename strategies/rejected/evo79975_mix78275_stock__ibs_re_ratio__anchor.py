"""Backlog idea #79975 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_33682; sp1_ibs_reversion_19404; g_ratio_xli_xlu_50_tqqq_shy; sp2_anchor_52w_37839 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 79975
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_33682; sp1_ibs_reversion_19404; g_ratio_xli_xlu_50_tqqq_shy; sp2_anchor_52w_37839 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "XLK", "TQQQ", "XLI", "XLU", "SHY", "IWM", "QLD", "GLD", "SPY"]
    trade_symbols = ["QQQ", "TLT", "XLK", "TQQQ", "SHY", "QLD", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 8, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'anchor_52w', 'symbols': ['IWM', 'QLD', 'GLD'], 'params': {'anchor': 'IWM', 'risk_on': 'QLD', 'risk_off': 'GLD', 'window': 252, 'hist': 'all', 'beta': 0.25, 'mode': 'rank', 'freq': 'W', 'lookback': 756, 'q': 0.3}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = ['market_trend']
