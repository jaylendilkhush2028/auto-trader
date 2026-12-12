"""Backlog idea #325479 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp18_sma_switch_213875; sp18_protective_aa_214358; g_sma_tqqq_200_w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325479
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp18_sma_switch_213875; sp18_protective_aa_214358; g_sma_tqqq_200_w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SPY", "IEF", "XLK", "SHY", "SMH", "XLY", "XLV", "IWM", "GLD", "TQQQ"]
    trade_symbols = ["XLK", "SHY", "QQQ", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'SPY', 'IEF', 'XLK', 'SHY'], 'params': {'on': 'QQQ', 'n': 192, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 6, 'protection': 0, 'n': 252}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
