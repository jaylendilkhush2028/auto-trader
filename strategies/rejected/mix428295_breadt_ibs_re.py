"""Backlog idea #428295 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_bscaled_multi_200_qld_shy; ix369398_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428295
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_bscaled_multi_200_qld_shy; ix369398_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "QLD", "SHY", "XLK"]
    trade_symbols = ["QLD", "SHY", "XLK"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['breakeven'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
