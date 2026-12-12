"""Backlog idea #325343 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_bscaled_multi_200_qld_ief; sp18_protective_aa_214192.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325343
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_bscaled_multi_200_qld_ief; sp18_protective_aa_214192."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "QLD", "XLK", "SMH", "XLY", "XLV", "SHY"]
    trade_symbols = ["QLD", "IEF", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SPY', 'SHY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 8, 'protection': 2, 'n': 126}, 'overlays': [], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF']}], 'risk_parity': True}
    overlays = []
