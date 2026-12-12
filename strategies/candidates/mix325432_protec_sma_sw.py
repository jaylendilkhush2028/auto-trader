"""Backlog idea #325432 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp18_protective_aa_214197; sp18_sma_switch_213943.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325432
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp18_protective_aa_214197; sp18_sma_switch_213943."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY", "GLD", "SHY", "QLD", "TQQQ"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 5, 'protection': 1, 'n': 189}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SHY', 'QLD', 'TQQQ', 'IEF'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
