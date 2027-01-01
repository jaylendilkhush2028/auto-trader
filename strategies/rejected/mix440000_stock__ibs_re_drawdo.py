"""Backlog idea #440000 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix379978_stock_bond_corr_regime; ix381742_ibs_reversion; g_ddc_tqqq_10_20.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 440000
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix379978_stock_bond_corr_regime; ix381742_ibs_reversion; g_ddc_tqqq_10_20."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "TLT", "GLD", "TQQQ", "SMH"]
    trade_symbols = ["QQQ", "IEF", "TLT", "GLD", "TQQQ", "SMH"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'GLD', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 200}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.225, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.1, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
